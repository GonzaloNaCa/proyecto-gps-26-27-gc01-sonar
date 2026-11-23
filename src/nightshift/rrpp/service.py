"""
Servicio Gestor de RRPP y Enlaces de Invitación (US-010).
"""
from datetime import datetime, timezone
import hashlib
import secrets
from typing import Dict, List, Optional, Tuple

from .models import (
    CondicionTramo,
    EnlaceInvitacion,
    ListaInvitados,
    PerfilRRPP,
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
