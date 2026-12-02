"""Modelos de datos para el modulo de Relaciones Publicas y listas (EP-003)."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, time
from enum import Enum


@dataclass(frozen=True)
class RRPPTimeWindow:
    """Tramo horario y tarifa configurada para una lista de RRPP (US-010)."""

    label: str
    cutoff_time: time
    price: float
    condition_description: str


@dataclass(frozen=True)
class GuestList:
    """Lista de invitados publicada por un RRPP autorizado (US-010)."""

    token: str
    invitation_url: str
    rrpp_synthetic_id: str
    event_id: str
    windows: tuple[RRPPTimeWindow, ...]
    fallback_price: float
    timezone_name: str | None
    is_open: bool = True


@dataclass(frozen=True)
class InvitationLinkResult:
    """Resultado de crear una lista y generar enlace de invitacion (US-010)."""

    success: bool
    message: str
    guest_list: GuestList | None = None
    manual_copy_fallback: str | None = None


class GuestRegistrationStatus(str, Enum):
    """Estado de una inscripcion en lista dinamica de RRPP (US-012)."""

    REGISTERED = "REGISTERED"
    EXISTING = "EXISTING"
    LIST_CLOSED = "LIST_CLOSED"
    INVALID_LINK = "INVALID_LINK"
    REJECTED_PII = "REJECTED_PII"
    TIMEZONE_MISSING = "TIMEZONE_MISSING"


@dataclass(frozen=True)
class GuestListRegistration:
    """Inscripcion sintetica de un asistente en una lista de RRPP (US-012)."""

    qr_code: str
    list_token: str
    rrpp_synthetic_id: str
    event_id: str
    event_day: str
    synthetic_identity: str
    registered_at: datetime


@dataclass(frozen=True)
class RegistrationResult:
    """Resultado de apuntarse a una lista con condiciones dinamicas (US-012)."""

    status: GuestRegistrationStatus
    message: str
    registration: GuestListRegistration | None = None


class BoundaryPolicy(str, Enum):
    """Regla aprobada para el instante exacto del limite horario (US-013)."""

    INCLUSIVE = "INCLUSIVE"
    EXCLUSIVE = "EXCLUSIVE"


class GuestAccessStatus(str, Enum):
    """Decision en puerta para un QR de lista de invitados (US-013)."""

    VALID_IN_WINDOW = "Acceso Valido en Tramo"
    OUT_OF_TIME = "Fuera de hora"
    ALREADY_USED = "Referencia ya utilizada"
    INVALID_QR = "Referencia invalida"
    UNCONFIRMED_CONFIG = "Condicion no confirmada"


@dataclass(frozen=True)
class GuestAccessDecision:
    """Resultado determinista de validar un QR de lista en puerta (US-013)."""

    qr_code: str
    status: GuestAccessStatus
    icon: str
    message: str
    applied_price: float | None
    admitted: bool


@dataclass(frozen=True)
class CommissionSummary:
    """Resumen de rendimiento y comisiones simuladas de un RRPP (US-011)."""

    rrpp_synthetic_id: str
    attributed_registrations: int
    validated_unique_attendees: int
    approved_rate: float | None
    simulated_commission: float | None
    commission_status: str
