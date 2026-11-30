"""Pruebas unitarias para US-006: Consultar cartelera de eventos."""
from datetime import datetime, timezone

from nightshift.entradas import EntradasService, EventItem


def test_upcoming_events_sorted_chronologically_excluding_past() -> None:
    past = EventItem(
        event_id="EVT-OLD",
        name="Fiesta Pasada",
        starts_at=datetime(2026, 1, 10, 23, 0, tzinfo=timezone.utc),
        general_price=10.0,
        vip_price=30.0,
        poster_url="/old.png",
        poster_alt_text="Cartel pasado",
    )
    later = EventItem(
        event_id="EVT-LATER",
        name="Fiesta Diciembre",
        starts_at=datetime(2026, 12, 20, 23, 0, tzinfo=timezone.utc),
        general_price=20.0,
        vip_price=50.0,
        poster_url="/later.png",
        poster_alt_text="Cartel diciembre",
    )
    sooner = EventItem(
        event_id="EVT-SOON",
        name="Fiesta Noviembre",
        starts_at=datetime(2026, 11, 28, 23, 0, tzinfo=timezone.utc),
        general_price=15.0,
        vip_price=40.0,
        poster_url="/soon.png",
        poster_alt_text="Cartel noviembre",
    )
    service = EntradasService(events=[past, later, sooner])
    ref = datetime(2026, 11, 26, 12, 0, tzinfo=timezone.utc)

    resp = service.list_upcoming_events(reference_time=ref)

    assert resp.status == "OK"
    assert [e.event_id for e in resp.events] == ["EVT-SOON", "EVT-LATER"]


def test_empty_and_unavailable_catalog() -> None:
    service = EntradasService(events=[])
    empty = service.list_upcoming_events()
    assert empty.status == "EMPTY"
    assert empty.events == ()

    service.set_catalog_availability(False)
    down = service.list_upcoming_events()
    assert down.status == "UNAVAILABLE"
    assert down.can_retry is True
