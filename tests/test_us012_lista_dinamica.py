"""Pruebas unitarias para US-012: Apuntarse a lista con condiciones dinamicas."""
from datetime import time

from nightshift.rrpp import GuestRegistrationStatus, RRPPService, RRPPTimeWindow


def test_register_in_guest_list_is_idempotent_and_rejects_pii() -> None:
    service = RRPPService()
    windows = [RRPPTimeWindow("Antes 01:30", time(1, 30), 0.0, "Gratis")]
    gl = service.create_guest_list("RRPP", "RRPP-SYN-01", "EVT-01", windows, 15.0).guest_list
    assert gl is not None

    pii = service.register_in_guest_list(gl.token, "juan@correo.com", "2026-12-04")
    assert pii.status == GuestRegistrationStatus.REJECTED_PII

    first = service.register_in_guest_list(gl.token, "SYN-USR-100", "2026-12-04")
    second = service.register_in_guest_list(gl.token, "SYN-USR-100", "2026-12-04")
    assert first.status == GuestRegistrationStatus.REGISTERED
    assert second.status == GuestRegistrationStatus.EXISTING
    assert first.registration == second.registration


def test_closed_list_and_missing_timezone_prevent_registration() -> None:
    service = RRPPService()
    windows = [RRPPTimeWindow("Antes 01:30", time(1, 30), 0.0, "Gratis")]

    no_tz = service.create_guest_list(
        "RRPP", "RRPP-SYN-02", "EVT-02", windows, 15.0, timezone_name=None
    ).guest_list
    assert no_tz is not None
    res_tz = service.register_in_guest_list(no_tz.token, "SYN-USR-101", "2026-12-04")
    assert res_tz.status == GuestRegistrationStatus.TIMEZONE_MISSING

    open_list = service.create_guest_list("RRPP", "RRPP-SYN-01", "EVT-01", windows, 15.0).guest_list
    assert open_list is not None
    service.close_guest_list(open_list.token)
    closed = service.register_in_guest_list(open_list.token, "SYN-USR-102", "2026-12-04")
    assert closed.status == GuestRegistrationStatus.LIST_CLOSED
