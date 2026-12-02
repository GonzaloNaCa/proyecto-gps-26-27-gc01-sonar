"""Modelos de datos para el modulo de venta anticipada de entradas (EP-002)."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


@dataclass(frozen=True)
class EventItem:
    """Evento sintetico de la cartelera de Velvet Nights (US-006)."""

    event_id: str
    name: str
    starts_at: datetime
    general_price: float
    vip_price: float
    poster_url: str
    poster_alt_text: str
    available: bool = True


@dataclass(frozen=True)
class EventCatalogResponse:
    """Respuesta accesible de consulta de cartelera (US-006)."""

    events: tuple[EventItem, ...]
    status: str
    message: str
    can_retry: bool = False


class TicketType(str, Enum):
    """Tipos de entrada admitidos en la simulacion de compra (US-007)."""

    GENERAL = "General"
    VIP = "VIP"


class PurchaseStatus(str, Enum):
    """Resultado de la simulacion de compra anticipada (US-007)."""

    CONFIRMED = "CONFIRMED"
    FAILED = "FAILED"
    REJECTED_PII = "REJECTED_PII"
    EVENT_UNAVAILABLE = "EVENT_UNAVAILABLE"


@dataclass(frozen=True)
class PurchasedTicket:
    """Entrada sintetica emitida tras compra simulada (US-007)."""

    locator: str
    qr_code: str
    event_id: str
    synthetic_identity: str
    ticket_type: TicketType
    price: float
    rrpp_token: str | None
    created_at: datetime


@dataclass(frozen=True)
class PurchaseResult:
    """Resultado de una solicitud de compra simulada (US-007)."""

    status: PurchaseStatus
    message: str
    ticket: PurchasedTicket | None = None
    can_retry: bool = False


class EmailDeliveryStatus(str, Enum):
    """Estado del envio de entrada al buzon sintetico de prueba (US-008)."""

    SENT = "SENT"
    PENDING_SERVICE_UNAVAILABLE = "PENDING_SERVICE_UNAVAILABLE"
    REJECTED_NON_SYNTHETIC = "REJECTED_NON_SYNTHETIC"
    TICKET_NOT_FOUND = "TICKET_NOT_FOUND"


@dataclass(frozen=True)
class TicketEmailDelivery:
    """Registro de envio de correo sintetico de entrada (US-008)."""

    locator: str
    recipient_mailbox: str
    subject: str
    body_summary: str
    qr_payload: str
    status: EmailDeliveryStatus
    message: str


class TicketValidityState(str, Enum):
    """Estado observable de validez de una entrada (US-009)."""

    VALID = "Valida"
    USED = "Ya Utilizada"
    UNCONFIRMED = "No Confirmada"


@dataclass(frozen=True)
class TicketValidityReport:
    """Respuesta de consulta en Mis Entradas (US-009)."""

    locator: str
    state: TicketValidityState
    icon: str
    message: str
    can_retry: bool = False
