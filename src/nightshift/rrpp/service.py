"""
Servicio Gestor de RRPP y Enlaces de Invitación (US-010).
"""
from datetime import datetime, timezone
import hashlib
import secrets
from typing import Dict, List, Optional, Tuple

from .models import (
    AsistenteAtribuido,
    CondicionTramo,
    EnlaceInvitacion,
    ListaInvitados,
    PerfilRRPP,
    ResumenComisionesRRPP,
)


class AccesoDenegadoError(Exception):
    """Lanzada cuando un usuario sin rol RRPP intenta realizar operaciones de RRPP."""
    pass


class ValidacionListaError(Exception):
    """Lanzada cuando una lista carece de condiciones obligatorias."""
    pass


class GestorRRPP:
    BASE_URL = "https://velvetnights.synthetic/invitacion"

    def __init__(self):
        self._perfiles_rrpp: Dict[str, PerfilRRPP] = {}
        self._listas: Dict[str, ListaInvitados] = {}
        self._enlaces_por_token: Dict[str, EnlaceInvitacion] = {}
        self._enlaces_por_lista: Dict[str, EnlaceInvitacion] = {}
        self._asistentes_atribuidos: Dict[str, AsistenteAtribuido] = {}
        self._tarifa_comision_aprobada: Optional[float] = None

    def registrar_perfil_rrpp(self, perfil: PerfilRRPP):
        """Registra un perfil sintético de RRPP en el sistema."""
        self._perfiles_rrpp[perfil.id_rrpp] = perfil

    def crear_lista_invitacion(
        self,
        usuario_solicitante: PerfilRRPP,
        id_evento: str,
        nombre_evento: str,
        condiciones: List[CondicionTramo],
    ) -> Tuple[ListaInvitados, EnlaceInvitacion]:
        """
        Crea una lista de invitados y genera su enlace único (US-010).
        """
        # US-010-AC-05: Validación estricta de rol RRPP
        if not usuario_solicitante or usuario_solicitante.rol != "RRPP" or not usuario_solicitante.es_activo:
            raise AccesoDenegadoError("Solo usuarios autorizados con rol RRPP pueden crear listas y enlaces.")

        # US-010-AC-08: Validación de campos obligatorios
        if not id_evento or not id_evento.strip():
            raise ValidacionListaError("Dato obligatorio faltante: El identificador del evento es requerido.")

        if not condiciones or len(condiciones) == 0:
            raise ValidacionListaError("Dato obligatorio faltante: Debe incluirse al menos un tramo de condiciones.")

        for tramo in condiciones:
            if not tramo.hora_limite or tramo.precio_simulado is None:
                raise ValidacionListaError("Dato obligatorio faltante: Cada tramo requiere hora limite y precio.")

        # Generación de la lista
        id_lista = f"LISTA-{usuario_solicitante.id_rrpp}-{id_evento}-{secrets.token_hex(4)}"
        lista = ListaInvitados(
            id_lista=id_lista,
            id_rrpp=usuario_solicitante.id_rrpp,
            id_evento=id_evento,
            nombre_evento=nombre_evento,
            condiciones=condiciones,
            activa=True,
            fecha_creacion=datetime.now(timezone.utc),
        )
        self._listas[id_lista] = lista

        # US-010-AC-02: Generación de token y ofuscación de identidad (sin exponer datos personales)
        id_ofuscado = hashlib.sha256(usuario_solicitante.id_rrpp.encode()).hexdigest()[:10]
        token_seguro = secrets.token_urlsafe(16)
        id_enlace = f"LNK-{token_seguro[:8]}"
        url = f"{self.BASE_URL}?token={token_seguro}&ref={id_ofuscado}&ev={id_evento}"

        enlace = EnlaceInvitacion(
            id_enlace=id_enlace,
            token_seguro=token_seguro,
            url_completa=url,
            id_lista=id_lista,
            id_rrpp_ofuscado=id_ofuscado,
        )

        self._enlaces_por_token[token_seguro] = enlace
        self._enlaces_por_lista[id_lista] = enlace

        return lista, enlace

    def validar_enlace(self, token_seguro: str) -> Optional[Tuple[ListaInvitados, EnlaceInvitacion]]:
        """
        US-010-AC-06: Valida si un enlace existe y no ha sido alterado.
        Devuelve None si el token es desconocido o alterado.
        """
        if not token_seguro or token_seguro not in self._enlaces_por_token:
            return None

        enlace = self._enlaces_por_token[token_seguro]
        lista = self._listas.get(enlace.id_lista)
        if not lista or not lista.activa:
            return None

        return lista, enlace

    def obtener_texto_copia_portapapeles(self, id_lista: str) -> Tuple[str, str]:
        """
        US-010-AC-03 y AC-04: Proporciona la URL para el portapapeles y una alternativa manual legible.
        """
        if id_lista not in self._enlaces_por_lista:
            raise KeyError("Lista no encontrada")

        enlace = self._enlaces_por_lista[id_lista]
        lista = self._listas[id_lista]

        resumen_condiciones = "; ".join(
            f"{c.descripcion} (hasta {c.hora_limite}, {c.precio_simulado:.2f}€)"
            for c in lista.condiciones
        )
        texto_compartir = (
            f"¡Unete a mi lista para {lista.nombre_evento}!\n"
            f"Condiciones: {resumen_condiciones}\n"
            f"Accede aqui: {enlace.url_completa}"
        )
        return enlace.url_completa, texto_compartir

    def configurar_tarifa_comision(self, tarifa: Optional[float]):
        """
        Configura la tarifa aprobada por administracion (€/asistente validado).
        Si es None, la tarifa se considera pendiente de aprobacion (US-011-AC-02).
        """
        if tarifa is not None and tarifa < 0:
            raise ValueError("La tarifa de comision no puede ser negativa")
        self._tarifa_comision_aprobada = tarifa

    def atribuir_asistente(
        self,
        id_ticket_o_asistente: str,
        id_rrpp: str,
        id_lista: str,
        timestamp: Optional[datetime] = None,
    ) -> AsistenteAtribuido:
        """
        Registra una inscripcion/compra atribuida al enlace del RRPP (US-011-AC-03).
        No genera comision hasta que el asistente sea validado en la puerta.
        """
        ts = timestamp or datetime.now(timezone.utc)
        if id_ticket_o_asistente in self._asistentes_atribuidos:
            # Retorna el existente de forma idempotente
            return self._asistentes_atribuidos[id_ticket_o_asistente]

        asistente = AsistenteAtribuido(
            id_ticket_o_asistente=id_ticket_o_asistente,
            id_rrpp=id_rrpp,
            id_lista=id_lista,
            fecha_inscripcion=ts,
            validado_en_puerta=False,
        )
        self._asistentes_atribuidos[id_ticket_o_asistente] = asistente
        return asistente

    def validar_asistente_en_puerta(
        self,
        id_ticket_o_asistente: str,
        timestamp: Optional[datetime] = None,
    ) -> bool:
        """
        US-011-AC-01 y AC-04: Marca el asistente como validado en puerta de forma reactiva e idempotente.
        Retorna True si es la primera validacion; False si no estaba atribuido o ya fue validado antes.
        """
        ts = timestamp or datetime.now(timezone.utc)
        if id_ticket_o_asistente not in self._asistentes_atribuidos:
            return False

        asistente = self._asistentes_atribuidos[id_ticket_o_asistente]
        if asistente.validado_en_puerta:
            # Idempotencia: una validacion duplicada no se cuenta dos veces
            return False

        asistente.validado_en_puerta = True
        asistente.fecha_validacion = ts
        return True

    def consultar_comisiones_rrpp(self, id_rrpp: str) -> ResumenComisionesRRPP:
        """
        US-011: Consulta el resumen de asistentes validados y comisiones acumuladas.
        """
        perfil = self._perfiles_rrpp.get(id_rrpp)
        nombre = perfil.nombre_publico if perfil else f"RRPP-{id_rrpp}"

        atribuidos_rrpp = [a for a in self._asistentes_atribuidos.values() if a.id_rrpp == id_rrpp]
        total_inscripciones = len(atribuidos_rrpp)
        # Solo cuentan asistentes unicos con validado_en_puerta = True
        validados_unicos = len([a for a in atribuidos_rrpp if a.validado_en_puerta])

        if self._tarifa_comision_aprobada is not None:
            tarifa_ok = True
            comision_total = round(validados_unicos * self._tarifa_comision_aprobada, 2)
            tarifa_valor = self._tarifa_comision_aprobada
            mensaje = f"Comision calculada: {validados_unicos} asistentes validados a {tarifa_valor:.2f} €/persona."
        else:
            tarifa_ok = False
            comision_total = None
            tarifa_valor = None
            mensaje = "Comision pendiente: Tarifa oficial aun no ratificada por Administracion."

        return ResumenComisionesRRPP(
            id_rrpp=id_rrpp,
            nombre_rrpp=nombre,
            inscripciones_totales=total_inscripciones,
            asistentes_validados=validados_unicos,
            tarifa_por_asistente=tarifa_valor,
            tarifa_aprobada=tarifa_ok,
            comision_simulada_total=comision_total,
            mensaje_estado=mensaje,
        )

