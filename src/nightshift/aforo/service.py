"""
Servicio Gestor de Aforo en tiempo real (US-002).
"""
from datetime import datetime, timezone
import threading
from typing import List, Optional, Tuple
import uuid

from .models import (
    CapacidadConfigurada,
    EstadoAforo,
    FranjaHoraria,
    HistorialAccesos,
    NivelAlerta,
    RegistroAcceso,
    TipoAcceso,
)


class CapacidadExcedidaError(Exception):
    """Lanzada cuando se intenta registrar una entrada con aforo al 100%."""
    pass


class SalidaInvalidaError(Exception):
    """Lanzada cuando se intenta una salida con aforo en cero."""
    pass


class GestorAforo:
    def __init__(self, configuracion: CapacidadConfigurada):
        self._config = configuracion
        self._lock = threading.Lock()
        self._entradas: List[RegistroAcceso] = []
        self._salidas: List[RegistroAcceso] = []
        self._entradas_unicas_ids = set()
        self._salidas_unicas_ids = set()
        self._sincronizado = True
        self._ultima_actualizacion = datetime.now(timezone.utc)

    @property
    def configuracion(self) -> CapacidadConfigurada:
        return self._config

    @property
    def sincronizado(self) -> bool:
        return self._sincronizado

    @sincronizado.setter
    def sincronizado(self, valor: bool):
        with self._lock:
            self._sincronizado = valor
            self._ultima_actualizacion = datetime.now(timezone.utc)

    def registrar_entrada(self, id_ticket: str, timestamp: Optional[datetime] = None) -> Tuple[bool, str]:
        """
        Registra una entrada confirmada (US-001/US-002).
        Protegido por cerrojo para evitar condiciones de carrera en entradas concurrentes.
        """
        ts = timestamp or datetime.now(timezone.utc)
        with self._lock:
            # Comprobación de duplicidad de ticket
            if id_ticket in self._entradas_unicas_ids:
                reg = RegistroAcceso(
                    id_registro=str(uuid.uuid4()),
                    tipo=TipoAcceso.ENTRADA,
                    id_ticket_o_identidad=id_ticket,
                    timestamp=ts,
                    aplicado=False,
                    motivo_rechazo="Entrada Duplicada: El QR ya ha sido validado",
                )
                self._entradas.append(reg)
                return False, "Entrada Duplicada"

            # Comprobación de aforo actual
            ocupacion_actual = self._calcular_ocupacion_interna()
            if ocupacion_actual >= self._config.capacidad_maxima:
                reg = RegistroAcceso(
                    id_registro=str(uuid.uuid4()),
                    tipo=TipoAcceso.ENTRADA,
                    id_ticket_o_identidad=id_ticket,
                    timestamp=ts,
                    aplicado=False,
                    motivo_rechazo="Aforo Completo: Capacidad maxima alcanzada",
                )
                self._entradas.append(reg)
                return False, "Aforo Completo"

            # Entrada confirmada
            self._entradas_unicas_ids.add(id_ticket)
            reg = RegistroAcceso(
                id_registro=str(uuid.uuid4()),
                tipo=TipoAcceso.ENTRADA,
                id_ticket_o_identidad=id_ticket,
                timestamp=ts,
                aplicado=True,
            )
            self._entradas.append(reg)
            self._ultima_actualizacion = datetime.now(timezone.utc)
            return True, "Acceso Permitido"

    def registrar_salida(self, id_identidad_o_evento: Optional[str] = None, timestamp: Optional[datetime] = None) -> Tuple[bool, str]:
        """
        Registra una salida confirmada (US-003/US-002).
        Garantiza que la ocupación nunca sea inferior a cero.
        """
        ts = timestamp or datetime.now(timezone.utc)
        identificador = id_identidad_o_evento or f"salida-{uuid.uuid4()}"
        with self._lock:
            ocupacion_actual = self._calcular_ocupacion_interna()
            if ocupacion_actual <= 0:
                reg = RegistroAcceso(
                    id_registro=str(uuid.uuid4()),
                    tipo=TipoAcceso.SALIDA,
                    id_ticket_o_identidad=identificador,
                    timestamp=ts,
                    aplicado=False,
                    motivo_rechazo="Aforo en cero: No se pueden registrar salidas sin asistentes en sala",
                )
                self._salidas.append(reg)
                return False, "No aplicable: Ocupacion en cero"

            reg = RegistroAcceso(
                id_registro=str(uuid.uuid4()),
                tipo=TipoAcceso.SALIDA,
                id_ticket_o_identidad=identificador,
                timestamp=ts,
                aplicado=True,
            )
            self._salidas.append(reg)
            self._ultima_actualizacion = datetime.now(timezone.utc)
            return True, "Salida Registrada"

    def _calcular_ocupacion_interna(self) -> int:
        entradas_validas = sum(1 for e in self._entradas if e.aplicado)
        salidas_validas = sum(1 for s in self._salidas if s.aplicado)
        ocupacion = self._config.aforo_inicial + entradas_validas - salidas_validas
        return max(0, ocupacion)

    def obtener_estado_aforo(self) -> EstadoAforo:
        """
        Devuelve el estado consolidado de aforo en tiempo real (US-002).
        """
        with self._lock:
            ocupacion = self._calcular_ocupacion_interna()
            capacidad = self._config.capacidad_maxima
            porcentaje = round((ocupacion / capacidad) * 100, 2)

            entradas_totales = sum(1 for e in self._entradas if e.aplicado)
            salidas_totales = sum(1 for s in self._salidas if s.aplicado)

            if ocupacion >= capacidad:
                nivel = NivelAlerta.COMPLETO_100
                mensaje = "[!] ALERTA CRITICA: Aforo al 100% alcanzado. Nuevos accesos bloqueados."
                bloqueo = True
            elif porcentaje >= 90.0:
                nivel = NivelAlerta.ADVERTENCIA_90
                mensaje = "[*] ADVERTENCIA: Aforo al 90% alcanzado. Se recomienda moderar acceso."
                bloqueo = False
            else:
                nivel = NivelAlerta.NORMAL
                mensaje = "[OK] Aforo en rango operativo normal."
                bloqueo = False

            return EstadoAforo(
                id_sesion=self._config.id_sesion,
                capacidad_maxima=capacidad,
                ocupacion_actual=ocupacion,
                porcentaje_ocupacion=porcentaje,
                nivel_alerta=nivel,
                mensaje_alerta=mensaje,
                bloqueo_nuevas_entradas=bloqueo,
                sincronizado=self._sincronizado,
                ultima_actualizacion=self._ultima_actualizacion,
                entradas_totales=entradas_totales,
                salidas_totales=salidas_totales,
            )

    def obtener_historial_por_franja_horaria(self, intervalo_minutos: int = 60) -> HistorialAccesos:
        """
        Consulta el historial de accesos agrupados en intervalos de tiempo para la sesion actual (US-005).
        Opera sobre una instantanea de los registros para evitar bloquear o degradar el contador en vivo.
        """
        with self._lock:
            entradas_validas = [e for e in self._entradas if e.aplicado]

        if not entradas_validas:
            return HistorialAccesos(
                id_sesion=self._config.id_sesion,
                es_vacio=True,
                total_entradas_sesion=0,
                franjas=[],
                mensaje_estado="Sin eventos de acceso registrados en la sesion actual.",
            )

        # Agrupar entradas por intervalo
        grupos = {}
        for entrada in entradas_validas:
            ts = entrada.timestamp
            minuto_bloque = (ts.minute // intervalo_minutos) * intervalo_minutos
            inicio_dt = ts.replace(minute=minuto_bloque, second=0, microsecond=0)
            fin_dt = datetime.fromtimestamp(inicio_dt.timestamp() + (intervalo_minutos * 60), tz=ts.tzinfo)
            clave = (inicio_dt, fin_dt)
            grupos[clave] = grupos.get(clave, 0) + 1

        total_entradas = len(entradas_validas)
        franjas_ordenadas = []
        for (inicio_dt, fin_dt), count in sorted(grupos.items(), key=lambda x: x[0][0]):
            porcentaje = round((count / total_entradas) * 100, 2) if total_entradas > 0 else 0.0
            franjas_ordenadas.append(
                FranjaHoraria(
                    inicio=inicio_dt.strftime("%H:%M"),
                    fin=fin_dt.strftime("%H:%M"),
                    total_entradas=count,
                    porcentaje_del_total=porcentaje,
                )
            )

        return HistorialAccesos(
            id_sesion=self._config.id_sesion,
            es_vacio=False,
            total_entradas_sesion=total_entradas,
            franjas=franjas_ordenadas,
            mensaje_estado=f"Historial generado con {len(franjas_ordenadas)} intervalos horarios para la sesion.",
        )

    def reiniciar_jornada_sesion(self, nuevo_id_sesion: Optional[str] = None):
        """
        Cierra y reinicia la jornada/sesion actual de noche, limpiando los registros temporales (US-005-AC-03).
        """
        with self._lock:
            self._entradas.clear()
            self._salidas.clear()
            self._entradas_unicas_ids.clear()
            self._salidas_unicas_ids.clear()
            if nuevo_id_sesion:
                self._config = CapacidadConfigurada(
                    id_sesion=nuevo_id_sesion,
                    capacidad_maxima=self._config.capacidad_maxima,
                    aforo_inicial=0,
                    fuente_autorizada=self._config.fuente_autorizada,
                    zona_horaria=self._config.zona_horaria,
                )
            self._ultima_actualizacion = datetime.now(timezone.utc)

