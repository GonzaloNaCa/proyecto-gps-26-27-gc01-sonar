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
