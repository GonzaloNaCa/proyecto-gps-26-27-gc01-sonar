"""
Modelos de dominio para el control de aforo y accesos.
"""
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional


class TipoAcceso(str, Enum):
    ENTRADA = "ENTRADA"
    SALIDA = "SALIDA"


class NivelAlerta(str, Enum):
    NORMAL = "NORMAL"
    ADVERTENCIA_90 = "ADVERTENCIA_90"  # >= 90% capacidad
    COMPLETO_100 = "COMPLETO_100"      # 100% capacidad (bloqueo)


@dataclass(frozen=True)
class CapacidadConfigurada:
    id_sesion: str
    capacidad_maxima: int
    aforo_inicial: int = 0
    fuente_autorizada: str = "Direccion General Velvet Nights"
    zona_horaria: str = "Europe/Madrid"

    def __post_init__(self):
        if self.capacidad_maxima <= 0:
            raise ValueError("La capacidad maxima debe ser mayor que cero")
        if self.aforo_inicial < 0:
            raise ValueError("El aforo inicial no puede ser negativo")
        if self.aforo_inicial > self.capacidad_maxima:
            raise ValueError("El aforo inicial no puede exceder la capacidad maxima")


@dataclass
class RegistroAcceso:
    id_registro: str
    tipo: TipoAcceso
    id_ticket_o_identidad: str
    timestamp: datetime
    aplicado: bool = True
    motivo_rechazo: Optional[str] = None


@dataclass
class EstadoAforo:
    id_sesion: str
    capacidad_maxima: int
    ocupacion_actual: int
    porcentaje_ocupacion: float
    nivel_alerta: NivelAlerta
    mensaje_alerta: str
    bloqueo_nuevas_entradas: bool
    sincronizado: bool
    ultima_actualizacion: datetime
    entradas_totales: int
    salidas_totales: int


@dataclass
class FranjaHoraria:
    inicio: str  # formato ISO o HH:MM
    fin: str     # formato ISO o HH:MM
    total_entradas: int
    porcentaje_del_total: float = 0.0


@dataclass
class HistorialAccesos:
    id_sesion: str
    es_vacio: bool
    total_entradas_sesion: int
    franjas: list[FranjaHoraria]
    mensaje_estado: str

