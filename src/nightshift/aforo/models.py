"""Modelos de datos para el modulo de control de accesos y aforo (EP-001)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class ScanStatus(str, Enum):
    """Resultado posible al escanear un codigo QR en puerta (US-001)."""

    PERMITTED = "Acceso Permitido"
    DUPLICATE = "Entrada Duplicada"
    PENDING_OFFLINE = "Pendiente de Confirmacion (Sin Conexion)"
    INVALID = "QR Invalido o Alterado"
    CAPACITY_FULL = "Aforo Completo"
    EMERGENCY_SUSPENDED = "Accesos Suspendidos"


@dataclass(frozen=True)
class SyntheticTicket:
    """Representa una entrada sintetica sin datos personales (US-001)."""

    qr_code: str
    event_id: str
    signature: str
    synthetic_holder_id: str


@dataclass(frozen=True)
class ScanResult:
    """Resultado accesible de una validacion de QR en puerta (US-001)."""

    qr_code: str
    status: ScanStatus
    message: str
    icon: str
    admitted: bool
    validated_at: datetime | None = None
    recoverable: bool = True


@dataclass(frozen=True)
class OfflinePendingScan:
    """Intento de escaneo almacenado localmente sin conexion (US-001)."""

    qr_code: str
    device_id: str
    attempted_at: datetime


class OccupancyAlertLevel(str, Enum):
    """Niveles de alerta del contador de aforo en tiempo real (US-002)."""

    NORMAL = "NORMAL"
    WARNING_90 = "ADVERTENCIA_90"
    FULL_100 = "AFORO_COMPLETO"
    UNCONFIRMED = "DATO_NO_CONFIRMADO"


@dataclass(frozen=True)
class OccupancySnapshot:
    """Estado sincronizado del aforo de la sala (US-002)."""

    current_occupancy: int
    max_capacity: int
    validated_entries: int
    confirmed_exits: int
    occupancy_ratio: float
    alert_level: OccupancyAlertLevel
    alert_text: str
    alert_icon: str
    blinking: bool
    sound_alert: bool
    entry_blocked: bool
    is_confirmed: bool
    updated_at: datetime


@dataclass(frozen=True)
class ExitRecord:
    """Registro interno de una salida manual confirmada (US-003)."""

    request_id: str
    recorded_at: datetime


@dataclass(frozen=True)
class ExitResult:
    """Resultado de una solicitud de salida manual en puerta (US-003)."""

    request_id: str
    applied: bool
    pending: bool
    message: str
    current_occupancy: int
    recorded_at: datetime | None = None


class UserRole(str, Enum):
    """Roles autorizados para operaciones de control de acceso (US-004)."""

    ASISTENTE = "ASISTENTE"
    RRPP = "RRPP"
    PUERTA = "PUERTA"
    GERENTE = "GERENTE"
    ADMIN = "ADMIN"


@dataclass(frozen=True)
class DoorEmergencyState:
    """Estado global del cierre de emergencia en puerta (US-004)."""

    active: bool
    banner_text: str
    banner_icon: str
    camera_blocked: bool
    confirmed_devices: tuple[str, ...] = field(default_factory=tuple)
    unconfirmed_devices: tuple[str, ...] = field(default_factory=tuple)
    updated_at: datetime | None = None


@dataclass(frozen=True)
class EmergencyActionResult:
    """Resultado de activar o revertir el cierre de emergencia (US-004)."""

    success: bool
    message: str
    state: DoorEmergencyState


@dataclass(frozen=True)
class HourlyAccessBucket:
    """Agrupacion de entradas validadas en una franja de 60 minutos (US-005)."""

    hour_label: str
    count: int


@dataclass(frozen=True)
class AccessHistoryReport:
    """Informe de accesos por franja horaria de la sesion actual (US-005)."""

    session_id: str
    timezone_name: str | None
    status: str
    message: str
    buckets: tuple[HourlyAccessBucket, ...]
    total_entries: int
    is_empty: bool
    is_confirmed: bool
