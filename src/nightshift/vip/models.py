"""Modelos de datos para el modulo de reservas VIP y pagos compartidos (EP-004)."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class TableStatus(str, Enum):
    """Estado accesible de una mesa VIP en el plano del local (US-014)."""

    FREE = "Libre"
    OCCUPIED = "Ocupada"
    PENDING_PAYMENT = "Pendiente de Pago Compartido"


@dataclass(frozen=True)
class VipTable:
    """Mesa sintetica del plano interactivo de zonas VIP (US-014)."""

    table_id: str
    zone_name: str
    row: int
    col: int
    min_spend: float
    max_people: int
    status: TableStatus
    status_icon: str
    reserved_by: str | None = None


@dataclass(frozen=True)
class TableMapSnapshot:
    """Estado del mapa de mesas VIP con confirmacion de disponibilidad (US-014)."""

    tables: tuple[VipTable, ...]
    is_confirmed: bool
    message: str


@dataclass(frozen=True)
class TableReservationResult:
    """Resultado de reservar una mesa VIP con control de concurrencia (US-014)."""

    success: bool
    message: str
    table: VipTable | None = None
