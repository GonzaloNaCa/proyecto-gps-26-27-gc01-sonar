"""Pruebas unitarias para US-002: Visualizar contador de aforo en tiempo real."""
from concurrent.futures import ThreadPoolExecutor

from nightshift.aforo import AforoService, OccupancyAlertLevel, ScanStatus


def test_occupancy_warning_at_90_percent_and_block_at_100() -> None:
    service = AforoService(max_capacity=10)
    service.seed_synthetic_tickets(count=12)

    for idx in range(1, 10):
        assert service.scan_qr(f"QR-SYN-{idx:04d}").admitted is True

    snap_90 = service.get_occupancy_snapshot()
    assert snap_90.current_occupancy == 9
    assert snap_90.alert_level == OccupancyAlertLevel.WARNING_90
    assert snap_90.blinking is False
    assert snap_90.entry_blocked is False

    assert service.scan_qr("QR-SYN-0010").admitted is True
    snap_100 = service.get_occupancy_snapshot()
    assert snap_100.current_occupancy == 10
    assert snap_100.alert_level == OccupancyAlertLevel.FULL_100
    assert snap_100.sound_alert is True
    assert snap_100.entry_blocked is True

    blocked = service.scan_qr("QR-SYN-0011")
    assert blocked.admitted is False
    assert blocked.status == ScanStatus.CAPACITY_FULL


def test_unconfirmed_sync_state() -> None:
    service = AforoService(max_capacity=50)
    service.set_sync_status(False)

    snap = service.get_occupancy_snapshot()
    assert snap.is_confirmed is False
    assert snap.alert_level == OccupancyAlertLevel.UNCONFIRMED


def test_concurrent_entries_near_capacity_limit() -> None:
    service = AforoService(max_capacity=5)
    tickets = service.seed_synthetic_tickets(count=15)

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(service.scan_qr, [t.qr_code for t in tickets]))

    assert sum(1 for r in results if r.admitted) == 5
    assert service.get_occupancy_snapshot().current_occupancy == 5
