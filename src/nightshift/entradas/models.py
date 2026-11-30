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
