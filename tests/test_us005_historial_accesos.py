"""Pruebas unitarias para US-005: Consultar historial de accesos por franja horaria."""
from datetime import datetime, timezone

from nightshift.aforo import AforoService


def test_hourly_access_history_empty_and_grouped_by_60min() -> None:
    service = AforoService(max_capacity=50)
    empty_report = service.get_hourly_access_history("Europe/Madrid")
    assert empty_report.is_empty is True
    assert empty_report.total_entries == 0

    service.seed_synthetic_tickets(count=3)
    service.scan_qr("QR-SYN-0001", scanned_at=datetime(2026, 11, 20, 22, 15, tzinfo=timezone.utc))
    service.scan_qr("QR-SYN-0002", scanned_at=datetime(2026, 11, 20, 22, 45, tzinfo=timezone.utc))
    service.scan_qr("QR-SYN-0003", scanned_at=datetime(2026, 11, 20, 23, 10, tzinfo=timezone.utc))

    report = service.get_hourly_access_history("Europe/Madrid")
    assert report.is_empty is False
    assert report.total_entries == 3
    assert len(report.buckets) == 2
    assert report.buckets[0].hour_label == "23:00-23:59"
    assert report.buckets[0].count == 2
    assert report.buckets[1].hour_label == "00:00-00:59"
    assert report.buckets[1].count == 1


def test_hourly_history_handles_missing_timezone_and_session_reset() -> None:
    service = AforoService(max_capacity=50)
    service.register_ticket("QR-01", "EVT-01", "USR-01")
    service.scan_qr("QR-01", scanned_at=datetime(2026, 11, 20, 22, 15, tzinfo=timezone.utc))

    no_tz = service.get_hourly_access_history(timezone_name=None)
    assert no_tz.is_confirmed is False
    assert no_tz.status == "TIMEZONE_PENDING"

    service.close_session("SESSION-002")
    after_reset = service.get_hourly_access_history("Europe/Madrid")
    assert after_reset.session_id == "SESSION-002"
    assert after_reset.is_empty is True
