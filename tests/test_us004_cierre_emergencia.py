"""Pruebas unitarias para US-004: Cerrar puertas por emergencia o aforo superado."""
from nightshift.aforo import AforoService, ScanStatus, UserRole


def test_emergency_closure_requires_manager_and_double_confirmation() -> None:
    service = AforoService(max_capacity=50)
    service.register_ticket("QR-01", "EVT-01", "USR-01")

    denied_role = service.activate_emergency_closure(UserRole.PUERTA, double_confirmed=True)
    assert denied_role.success is False

    denied_confirm = service.activate_emergency_closure(UserRole.GERENTE, double_confirmed=False)
    assert denied_confirm.success is False

    ok = service.activate_emergency_closure(
        UserRole.GERENTE,
        double_confirmed=True,
        connected_devices=("DOOR-01", "DOOR-02"),
        offline_devices=("DOOR-03",),
    )
    assert ok.success is True
    assert ok.state.active is True
    assert ok.state.banner_text == "Accesos Suspendidos"
    assert ok.state.unconfirmed_devices == ("DOOR-03",)

    scan = service.scan_qr("QR-01")
    assert scan.admitted is False
    assert scan.status == ScanStatus.EMERGENCY_SUSPENDED


def test_only_manager_can_reopen_doors() -> None:
    service = AforoService(max_capacity=50)
    service.activate_emergency_closure(UserRole.GERENTE, double_confirmed=True)

    denied = service.deactivate_emergency_closure(UserRole.PUERTA)
    assert denied.success is False
    assert service.get_emergency_state().active is True

    reopened = service.deactivate_emergency_closure(UserRole.GERENTE)
    assert reopened.success is True
    assert service.get_emergency_state().active is False
