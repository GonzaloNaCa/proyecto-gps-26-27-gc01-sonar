"""Pruebas unitarias para US-003: Registrar salida manual de un cliente."""
from nightshift.aforo import AforoService


def test_manual_exit_decrements_occupancy_and_logs_timestamp() -> None:
    service = AforoService(max_capacity=10)
    service.register_ticket("QR-01", "EVT-01", "USR-01")
    service.scan_qr("QR-01")

    res = service.register_manual_exit("EXIT-001")

    assert res.applied is True
    assert res.current_occupancy == 0
    assert res.recorded_at is not None
    assert len(service.get_exit_log()) == 1


def test_manual_exit_is_idempotent_and_never_negative() -> None:
    service = AforoService(max_capacity=10)
    service.register_ticket("QR-01", "EVT-01", "USR-01")
    service.register_ticket("QR-02", "EVT-01", "USR-02")
    service.scan_qr("QR-01")
    service.scan_qr("QR-02")

    first = service.register_manual_exit("EXIT-DUP")
    second = service.register_manual_exit("EXIT-DUP")
    assert first.applied is True
    assert second.applied is False
    assert service.get_occupancy_snapshot().current_occupancy == 1

    service.register_manual_exit("EXIT-2")
    at_zero = service.register_manual_exit("EXIT-3")
    assert at_zero.applied is False
    assert at_zero.current_occupancy == 0


def test_offline_manual_exit_returns_pending() -> None:
    service = AforoService(max_capacity=10, initial_occupancy=3)
    res = service.register_manual_exit("EXIT-OFF", is_online=False)
    assert res.applied is False
    assert res.pending is True
    assert res.current_occupancy == 3
