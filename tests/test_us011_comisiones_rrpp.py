"""Pruebas unitarias para US-011: Consultar comisiones acumuladas."""
from datetime import datetime, time, timezone

from nightshift.rrpp import RRPPService, RRPPTimeWindow


def test_commission_counts_unique_validated_attendees_only() -> None:
    service = RRPPService()
    windows = [RRPPTimeWindow("Antes 01:30", time(1, 30), 0.0, "Gratis")]
    gl = service.create_guest_list("RRPP", "RRPP-SYN-99", "EVT-01", windows, 12.0).guest_list
    assert gl is not None

    reg1 = service.register_in_guest_list(gl.token, "SYN-USR-301", "2026-12-05").registration
    service.register_in_guest_list(gl.token, "SYN-USR-302", "2026-12-05")
    service.register_attributed_purchase("RRPP-SYN-99", "QR-TKT-001")
    assert reg1 is not None

    # Validar reg1 por lista y QR-TKT-001 en puerta (con reintento duplicado)
    service.validate_guest_list_qr(reg1.qr_code, datetime(2026, 12, 5, 0, 10, tzinfo=timezone.utc))
    service.record_door_validation("QR-TKT-001")
    service.record_door_validation("QR-TKT-001")

    pending_rate = service.get_commission_summary("RRPP-SYN-99", approved_rate=None)
    assert pending_rate.attributed_registrations == 3
    assert pending_rate.validated_unique_attendees == 2
    assert pending_rate.simulated_commission is None
    assert "Pendiente" in pending_rate.commission_status

    calculated = service.get_commission_summary("RRPP-SYN-99", approved_rate=3.5)
    assert calculated.validated_unique_attendees == 2
    assert calculated.simulated_commission == 7.0
