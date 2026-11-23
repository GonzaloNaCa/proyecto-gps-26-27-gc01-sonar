"""
Modelos de dominio para el sistema de RRPP y listas (US-010 y US-011).
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass(frozen=True)
class PerfilRRPP:
    id_rrpp: str                 # Ej. RRPP-SYNTH-001 (identificador sintético)
    nombre_publico: str          # Alias público (sin datos personales sensibles)
    es_activo: bool = True
    rol: str = "RRPP"


@dataclass
class CondicionTramo:
    hora_limite: str             # Ej. "01:30"
    precio_simulado: float       # Ej. 0.0 (gratis) o 10.0 €
    descripcion: str             # Ej. "Entrada gratis antes de la 1:30"


@dataclass
class ListaInvitados:
    id_lista: str
    id_rrpp: str
    id_evento: str
    nombre_evento: str
    condiciones: List[CondicionTramo]
    activa: bool = True
    fecha_creacion: Optional[datetime] = None


@dataclass
class EnlaceInvitacion:
    id_enlace: str
    token_seguro: str
    url_completa: str
    id_lista: str
    id_rrpp_ofuscado: str
    fecha_expiracion: Optional[datetime] = None


@dataclass
class AsistenteAtribuido:
    id_ticket_o_asistente: str
    id_rrpp: str
    id_lista: str
    fecha_inscripcion: datetime
    validado_en_puerta: bool = False
    fecha_validacion: Optional[datetime] = None


@dataclass
class ResumenComisionesRRPP:
    id_rrpp: str
    nombre_rrpp: str
    inscripciones_totales: int
    asistentes_validados: int
    tarifa_por_asistente: Optional[float]
    tarifa_aprobada: bool
    comision_simulada_total: Optional[float]
    mensaje_estado: str

