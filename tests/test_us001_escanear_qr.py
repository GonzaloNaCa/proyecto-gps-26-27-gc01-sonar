"""Pruebas unitarias para US-001: Escanear entrada con codigo QR."""
from concurrent.futures import ThreadPoolExecutor

from nightshift.aforo import AforoService, ScanStatus


def test_scan_valid_qr_permits_access() -> None:
    service = AforoService(max_capacity=100)
    service.register_ticket("QR-SYN-0001", "EVT-01", "USR-SYN-01")

    result = service.scan_qr("QR-SYN-0001")

    assert result.admitted is True
    assert result.status == ScanStatus.PERMITTED
    assert result.validated_at is not None


def test_scan_duplicate_qr_is_rejected() -> None:
    service = AforoService(max_capacity=100)
    service.register_ticket("QR-SYN-0001", "EVT-01", "USR-SYN-01")

    first = service.scan_qr("QR-SYN-0001")
    second = service.scan_qr("QR-SYN-0001")

    assert first.admitted is True
    assert second.admitted is False
    assert second.status == ScanStatus.DUPLICATE
    assert second.icon == "warning"


def test_scan_invalid_or_tampered_qr_is_denied() -> None:
    service = AforoService(max_capacity=100)
    service.register_ticket("QR-SYN-BAD", "EVT-01", "USR-SYN-01", signature="tampered")

    unknown = service.scan_qr("QR-UNKNOWN")
    tampered = service.scan_qr("QR-SYN-BAD")
    empty = service.scan_qr("")

    assert unknown.status == ScanStatus.INVALID
    assert tampered.status == ScanStatus.INVALID
    assert empty.status == ScanStatus.INVALID


def test_offline_scan_is_pending_and_sync_allows_only_one() -> None:
    service = AforoService(max_capacity=100)
    service.register_ticket("QR-SYN-OFF", "EVT-01", "USR-SYN-01")

    pending_1 = service.scan_qr("QR-SYN-OFF", device_id="DOOR-1", is_online=False)
    pending_2 = service.scan_qr("QR-SYN-OFF", device_id="DOOR-2", is_online=False)

    assert pending_1.status == ScanStatus.PENDING_OFFLINE
    assert pending_1.admitted is False
    assert pending_2.status == ScanStatus.PENDING_OFFLINE

    results = service.sync_offline_scans()
    admitted = [r for r in results if r.admitted]
    duplicates = [r for r in results if r.status == ScanStatus.DUPLICATE]
    assert len(admitted) == 1
    assert len(duplicates) == 1


def test_concurrent_scans_50_synthetic_tickets() -> None:
    service = AforoService(max_capacity=100)
    tickets = service.seed_synthetic_tickets(count=50)
    # Duplicar los 50 QRs para simular escaneos concurrentes
    codes = [t.qr_code for t in tickets] * 2

    with ThreadPoolExecutor(max_workers=10) as pool:
        results = list(pool.map(service.scan_qr, codes))

    assert sum(1 for r in results if r.admitted) == 50
    assert sum(1 for r in results if r.status == ScanStatus.DUPLICATE) == 50
