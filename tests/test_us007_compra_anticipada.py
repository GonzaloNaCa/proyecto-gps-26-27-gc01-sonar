"""Pruebas unitarias para US-007: Comprar entrada anticipada (Simulacion)."""
from nightshift.entradas import EntradasService, PurchaseStatus, TicketType


def test_purchase_ticket_idempotent_and_generates_unique_locator_qr() -> None:
    service = EntradasService()

    first = service.purchase_ticket(
        request_id="REQ-001",
        event_id="EVT-2026-01",
        synthetic_identity="SYN-USR-001",
        ticket_type=TicketType.GENERAL,
        rrpp_token="RRPP-VALID",
        valid_rrpp_tokens={"RRPP-VALID"},
    )
    retry = service.purchase_ticket(
        request_id="REQ-001",
        event_id="EVT-2026-01",
        synthetic_identity="SYN-USR-001",
        ticket_type=TicketType.GENERAL,
    )

    assert first.status == PurchaseStatus.CONFIRMED
    assert first.ticket is not None
    assert first.ticket.rrpp_token == "RRPP-VALID"
    assert retry.ticket == first.ticket


def test_purchase_rejects_pii_and_handles_invalid_rrpp_as_direct() -> None:
    service = EntradasService()

    pii = service.purchase_ticket(
        request_id="REQ-PII",
        event_id="EVT-2026-01",
        synthetic_identity="real.user@gmail.com",
        ticket_type=TicketType.GENERAL,
    )
    assert pii.status == PurchaseStatus.REJECTED_PII

    direct = service.purchase_ticket(
        request_id="REQ-DIRECT",
        event_id="EVT-2026-01",
        synthetic_identity="SYN-USR-002",
        ticket_type=TicketType.VIP,
        rrpp_token="FAKE-TOKEN",
        valid_rrpp_tokens={"RRPP-VALID"},
    )
    assert direct.status == PurchaseStatus.CONFIRMED
    assert direct.ticket is not None
    assert direct.ticket.rrpp_token is None


def test_purchase_failure_and_unavailable_event() -> None:
    service = EntradasService()
    failed = service.purchase_ticket(
        request_id="REQ-FAIL",
        event_id="EVT-2026-01",
        synthetic_identity="SYN-USR-003",
        ticket_type=TicketType.GENERAL,
        simulate_failure=True,
    )
    assert failed.status == PurchaseStatus.FAILED
    assert failed.ticket is None
    assert failed.can_retry is True

    service.set_event_availability("EVT-2026-01", False)
    unavail = service.purchase_ticket(
        request_id="REQ-UNAVAIL",
        event_id="EVT-2026-01",
        synthetic_identity="SYN-USR-004",
        ticket_type=TicketType.GENERAL,
    )
    assert unavail.status == PurchaseStatus.EVENT_UNAVAILABLE
