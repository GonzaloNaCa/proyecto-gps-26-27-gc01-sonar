"""Servicio de cartelera y venta anticipada simulada de entradas (EP-002)."""
from __future__ import annotations

import hashlib
import threading
from datetime import datetime, timezone

from nightshift.entradas.models import (
    EventCatalogResponse,
    EventItem,
)

_SYNTHETIC_PREFIX = "SYN-USR-"
_DEFAULT_TEST_MAILBOX = "sandbox-tickets@synthetic.velvetnights.local"


def _is_synthetic_identity(identity: str) -> bool:
    """Valida que la identidad pertenece al formato sintetico permitido sin PII."""
    return bool(identity) and identity.startswith(_SYNTHETIC_PREFIX) and "@" not in identity


class EntradasService:
    """Gestiona cartelera sintetica, compras simuladas, envios y validez."""

    def __init__(
        self,
        events: list[EventItem] | None = None,
        test_mailbox: str = _DEFAULT_TEST_MAILBOX,
    ) -> None:
        self._lock = threading.Lock()
        self._events: dict[str, EventItem] = {}
        initial_events = self._default_synthetic_events() if events is None else events
        for event in initial_events:
            self._events[event.event_id] = event
        self._catalog_available = True
        self._test_mailbox = test_mailbox
        self._mail_service_available = True
        self._purchases_by_request: dict[str, object] = {}
        self._tickets_by_locator: dict[str, object] = {}
        self._used_qrs: set[str] = set()
        self._email_deliveries: dict[str, object] = {}

    @staticmethod
    def _default_synthetic_events() -> list[EventItem]:
        return [
            EventItem(
                event_id="EVT-2026-01",
                name="Velvet Opening Night",
                starts_at=datetime(2026, 12, 4, 23, 30, tzinfo=timezone.utc),
                general_price=15.0,
                vip_price=40.0,
                poster_url="/static/posters/velvet-opening.png",
                poster_alt_text="Cartel sintetico de Velvet Opening Night",
            ),
            EventItem(
                event_id="EVT-2026-02",
                name="Neon Pulse Session",
                starts_at=datetime(2026, 12, 11, 23, 59, tzinfo=timezone.utc),
                general_price=18.0,
                vip_price=45.0,
                poster_url="/static/posters/neon-pulse.png",
                poster_alt_text="Cartel sintetico de Neon Pulse Session",
            ),
        ]

    def set_catalog_availability(self, available: bool) -> None:
        """Simula disponibilidad del catalogo de eventos (US-006)."""
        with self._lock:
            self._catalog_available = available

    def set_event_availability(self, event_id: str, available: bool) -> None:
        """Actualiza si un evento esta disponible para reserva (US-006/US-007)."""
        with self._lock:
            event = self._events.get(event_id)
            if event is not None:
                self._events[event_id] = EventItem(
                    event_id=event.event_id,
                    name=event.name,
                    starts_at=event.starts_at,
                    general_price=event.general_price,
                    vip_price=event.vip_price,
                    poster_url=event.poster_url,
                    poster_alt_text=event.poster_alt_text,
                    available=available,
                )

    def list_upcoming_events(
        self, reference_time: datetime | None = None
    ) -> EventCatalogResponse:
        """Devuelve eventos futuros ordenados cronologicamente por fecha mas proxima (US-006)."""
        now = reference_time or datetime.now(timezone.utc)
        with self._lock:
            if not self._catalog_available:
                return EventCatalogResponse(
                    events=(),
                    status="UNAVAILABLE",
                    message="Catalogo temporalmente no disponible. Pulse reintentar.",
                    can_retry=True,
                )
            upcoming = sorted(
                (e for e in self._events.values() if e.starts_at > now),
                key=lambda item: item.starts_at,
            )

        if not upcoming:
            return EventCatalogResponse(
                events=(),
                status="EMPTY",
                message="No hay eventos futuros programados en este momento.",
                can_retry=False,
            )

        return EventCatalogResponse(
            events=tuple(upcoming),
            status="OK",
            message="Cartelera cargada correctamente.",
            can_retry=False,
        )
