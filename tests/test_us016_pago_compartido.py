"""Pruebas unitarias para US-016: Pagar reserva compartida (Simulacion)."""
from datetime import datetime, timedelta, timezone

from nightshift.vip import SplitPaymentStatus, TableStatus, VipService


def test_shared_payment_confirms_only_at_100_percent() -> None:
    service = VipService()
    service.reserve_table("VIP-A1", "SYN-USR-001")
    service.add_bottle("VIP-A1", "BOT-01", quantity=2)  # 240 EUR
    service.add_bottle("VIP-A1", "BOT-04", quantity=2)  # 60 EUR -> Total 300 EUR

    start = datetime(2026, 12, 1, 18, 0, tzinfo=timezone.utc)
    session = service.create_shared_payment("VIP-A1", num_friends=3, created_at=start)
    assert session.total_amount == 300.0
    assert session.share_per_friend == 100.0
    assert session.status == SplitPaymentStatus.IN_PROGRESS

    p1 = service.simulate_participant_payment(session.share_token, "SYN-F1", 100.0, start)
    assert p1.success is True
    assert p1.session is not None
    assert p1.session.status == SplitPaymentStatus.IN_PROGRESS

    overpay = service.simulate_participant_payment(session.share_token, "SYN-F2", 150.0, start)
    assert overpay.success is False

    p2 = service.simulate_participant_payment(session.share_token, "SYN-F2", 100.0, start)
    p3 = service.simulate_participant_payment(session.share_token, "SYN-F3", 100.0, start)
    assert p2.success is True
    assert p3.success is True
    assert p3.session is not None
    assert p3.session.progress_percent == 100.0
    assert p3.session.status == SplitPaymentStatus.CONFIRMED
    assert service.get_table_details("VIP-A1").status == TableStatus.OCCUPIED


def test_shared_payment_expires_after_24_hours() -> None:
    service = VipService()
    start = datetime(2026, 12, 1, 18, 0, tzinfo=timezone.utc)
    session = service.create_shared_payment("VIP-B2", num_friends=2, created_at=start)

    late = start + timedelta(hours=25)
    expired = service.simulate_participant_payment(session.share_token, "SYN-F1", 75.0, late)
    assert expired.success is False
    assert expired.session is not None
    assert expired.session.status == SplitPaymentStatus.EXPIRED
