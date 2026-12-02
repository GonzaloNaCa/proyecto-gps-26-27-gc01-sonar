"""Pruebas unitarias para US-008: Recibir entrada por correo electronico."""
from nightshift.entradas import EmailDeliveryStatus, EntradasService, TicketType


def test_send_ticket_email_only_to_configured_synthetic_mailbox() -> None:
    service = EntradasService()
    purchase = service.purchase_ticket(
        request_id="REQ-MAIL-1",
        event_id="EVT-2026-01",
        synthetic_identity="SYN-USR-010",
        ticket_type=TicketType.GENERAL,
    )
    assert purchase.ticket is not None

    sent = service.send_ticket_email(purchase.ticket.locator)
    assert sent.status == EmailDeliveryStatus.SENT
    assert sent.qr_payload == purchase.ticket.qr_code

    blocked = service.send_ticket_email(purchase.ticket.locator, target_mailbox="persona@real.com")
    assert blocked.status == EmailDeliveryStatus.REJECTED_NON_SYNTHETIC


def test_mail_service_unavailable_keeps_confirmed_ticket() -> None:
    service = EntradasService()
    purchase = service.purchase_ticket(
        request_id="REQ-MAIL-2",
        event_id="EVT-2026-01",
        synthetic_identity="SYN-USR-011",
        ticket_type=TicketType.VIP,
    )
    assert purchase.ticket is not None
    service.set_mail_service_availability(False)

    pending = service.send_ticket_email(purchase.ticket.locator)
    assert pending.status == EmailDeliveryStatus.PENDING_SERVICE_UNAVAILABLE
    assert pending.qr_payload == purchase.ticket.qr_code
