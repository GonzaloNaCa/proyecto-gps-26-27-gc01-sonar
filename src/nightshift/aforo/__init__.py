"""Modulo de control de accesos y aforo en tiempo real (EP-001)."""
from nightshift.aforo.models import (
    ExitRecord,
    ExitResult,
    OccupancyAlertLevel,
    OccupancySnapshot,
    OfflinePendingScan,
    ScanResult,
    ScanStatus,
    SyntheticTicket,
)
from nightshift.aforo.service import AforoService, compute_qr_signature

__all__ = [
    "AforoService",
    "compute_qr_signature",
    "ExitRecord",
    "ExitResult",
    "OccupancyAlertLevel",
    "OccupancySnapshot",
    "OfflinePendingScan",
    "ScanResult",
    "ScanStatus",
    "SyntheticTicket",
]
