"""Pruebas unitarias para US-010: Generar enlace de invitacion de RRPP."""
from datetime import time

from nightshift.rrpp import RRPPService, RRPPTimeWindow


def test_create_guest_list_requires_rrpp_role_and_valid_fields() -> None:
    service = RRPPService()
    windows = [RRPPTimeWindow("Temprano", time(1, 30), 0.0, "Entrada gratis antes de 01:30")]

    denied = service.create_guest_list("ASISTENTE", "RRPP-SYN-01", "EVT-01", windows, 15.0)
    assert denied.success is False

    missing = service.create_guest_list("RRPP", "RRPP-SYN-01", "EVT-01", [], 15.0)
    assert missing.success is False

    created = service.create_guest_list("RRPP", "RRPP-SYN-01", "EVT-01", windows, 15.0)
    assert created.success is True
    assert created.guest_list is not None
    assert "RRPP-SYN-01" not in created.guest_list.invitation_url
    assert created.manual_copy_fallback == created.guest_list.invitation_url
    assert service.verify_invitation_token(created.guest_list.token) is not None
    assert service.verify_invitation_token("TOKEN-ALTERADO") is None
