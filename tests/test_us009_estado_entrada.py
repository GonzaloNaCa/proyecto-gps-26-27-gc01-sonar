"""Pruebas unitarias para US-009: Consultar estado de la entrada (Validez)."""
from nightshift.entradas import EntradasService, TicketType, TicketValidityState


def test_ticket_validity_updates_after_door_scan() -> None:
    service = EntradasService()
    purchase = service.purchase_ticket(
        request_id="REQ-VAL-1",
        event_id="EVT-2026-01",
        synthetic_identity="SYN-USR-020",
        ticket_type=TicketType.GENERAL,
    )
    assert purchase.ticket is not None

    valid = service.check_ticket_validity(purchase.ticket.locator)
    assert valid.state == TicketValidityState.VALID
    assert valid.icon == "check_circle"

    service.mark_qr_used(purchase.ticket.qr_code)
    used = service.check_ticket_validity(purchase.ticket.locator)
    assert used.state == TicketValidityState.USED
    assert used.icon == "cancel"


def test_unknown_locator_and_unsynced_status_return_unconfirmed() -> None:
    service = EntradasService()

    unknown = service.check_ticket_validity("LOC-UNKNOWN")
    assert unknown.state == TicketValidityState.UNCONFIRMED

    stale = service.check_ticket_validity("LOC-ANY", is_synced=False)
    assert stale.state == TicketValidityState.UNCONFIRMED
    assert stale.can_retry is True
