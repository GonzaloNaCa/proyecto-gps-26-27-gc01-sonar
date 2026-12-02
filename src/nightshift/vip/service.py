"""Servicio de mapa de mesas VIP, botellas y pago compartido simulado (EP-004)."""
from __future__ import annotations

import hashlib
import threading
from datetime import datetime, timedelta, timezone

from nightshift.vip.models import (
    BottleProduct,
    BottleSelectionSummary,
    OrderLine,
    TableMapSnapshot,
    TableReservationResult,
    TableStatus,
    VipTable,
)

_BASE_SHARE_URL = "https://velvetnights.synthetic.local/vip/pago"


class VipService:
    """Gestiona plano de mesas VIP, preseleccion de botellas y pagos compartidos."""

    def __init__(self, tables: list[VipTable] | None = None) -> None:
        self._lock = threading.Lock()
        self._tables: dict[str, VipTable] = {}
        initial_tables = self._default_synthetic_tables() if tables is None else tables
        for table in initial_tables:
            self._tables[table.table_id] = table
        self._bottle_orders: dict[str, dict[str, int]] = {}
        self._catalog: dict[str, object] = {}
        self._payment_sessions: dict[str, dict[str, object]] = {}

    @staticmethod
    def _default_synthetic_tables() -> list[VipTable]:
        return [
            VipTable("VIP-A1", "Cabina DJ", 0, 0, 250.0, 6, TableStatus.FREE, "check"),
            VipTable("VIP-A2", "Cabina DJ", 0, 1, 300.0, 8, TableStatus.FREE, "check"),
            VipTable("VIP-B1", "Pista Principal", 1, 0, 180.0, 5, TableStatus.FREE, "check"),
            VipTable("VIP-B2", "Terraza", 1, 1, 150.0, 4, TableStatus.FREE, "check"),
        ]

    def get_table_map(self, is_confirmed: bool = True) -> TableMapSnapshot:
        """Devuelve el plano de mesas VIP con texto e icono accesible (US-014)."""
        if not is_confirmed:
            return TableMapSnapshot(
                tables=(),
                is_confirmed=False,
                message="Disponibilidad no confirmada. No se puede garantizar el estado actual.",
            )
        with self._lock:
            ordered = tuple(sorted(self._tables.values(), key=lambda t: (t.row, t.col)))
        if not ordered:
            return TableMapSnapshot(
                tables=(),
                is_confirmed=True,
                message="No hay mesas VIP disponibles en el catalogo.",
            )
        return TableMapSnapshot(
            tables=ordered,
            is_confirmed=True,
            message="Mapa de mesas VIP actualizado.",
        )

    def get_table_details(self, table_id: str) -> VipTable | None:
        """Obtiene precio minimo y capacidad maxima de una mesa concreta (US-014)."""
        with self._lock:
            return self._tables.get(table_id)

    def reserve_table(
        self,
        table_id: str,
        synthetic_identity: str,
        connection_ok: bool = True,
    ) -> TableReservationResult:
        """Confirma reserva de una mesa libre evitando colisiones concurrentes (US-014)."""
        if not connection_ok:
            return TableReservationResult(
                success=False,
                message="Conexion perdida: resultado no confirmado. Reintente mas tarde.",
            )
        with self._lock:
            table = self._tables.get(table_id)
            if table is None:
                return TableReservationResult(
                    success=False,
                    message="La mesa seleccionada no existe.",
                )
            if table.status != TableStatus.FREE:
                return TableReservationResult(
                    success=False,
                    message="La mesa ya no esta disponible. Elija otra mesa libre.",
                    table=table,
                )
            updated = VipTable(
                table_id=table.table_id,
                zone_name=table.zone_name,
                row=table.row,
                col=table.col,
                min_spend=table.min_spend,
                max_people=table.max_people,
                status=TableStatus.OCCUPIED,
                status_icon="lock",
                reserved_by=synthetic_identity,
            )
            self._tables[table_id] = updated
            return TableReservationResult(
                success=True,
                message="Mesa VIP reservada correctamente.",
                table=updated,
            )


    def _ensure_bottle_catalog_unlocked(self) -> dict[str, BottleProduct]:
        if not self._catalog:
            defaults = [
                BottleProduct("BOT-01", "Vodka Velvet Reserve 70cl", "Destilados", 120.0),
                BottleProduct("BOT-02", "Gin Midnight Botanical 70cl", "Destilados", 110.0),
                BottleProduct("BOT-03", "Champagne Starlight Brut", "Espumosos", 160.0),
                BottleProduct("BOT-04", "Pack Refrescos Premium (10 uds)", "Complementos", 30.0),
            ]
            for prod in defaults:
                self._catalog[prod.product_id] = prod
        return self._catalog  # type: ignore[return-value]

    def list_bottle_catalog(self) -> tuple[BottleProduct, ...]:
        """Devuelve el catalogo estatico de botellas y complementos sinteticos (US-015)."""
        with self._lock:
            catalog = self._ensure_bottle_catalog_unlocked()
            return tuple(catalog.values())

    def add_bottle(self, table_id: str, product_id: str, quantity: int = 1) -> BottleSelectionSummary:
        """Anade botellas a la preseleccion de la mesa y recalcula total en tiempo real (US-015)."""
        if quantity <= 0:
            raise ValueError("La cantidad a anadir debe ser positiva.")
        with self._lock:
            if table_id not in self._tables:
                raise KeyError(f"Mesa desconocida: {table_id}")
            catalog = self._ensure_bottle_catalog_unlocked()
            if product_id not in catalog:
                raise KeyError(f"Producto desconocido: {product_id}")
            order = self._bottle_orders.setdefault(table_id, {})
            order[product_id] = order.get(product_id, 0) + quantity
            return self._build_bottle_summary_unlocked(table_id)

    def remove_bottle(
        self, table_id: str, product_id: str, quantity: int = 1
    ) -> BottleSelectionSummary:
        """Quita botellas de la preseleccion y recalcula total en tiempo real (US-015)."""
        if quantity <= 0:
            raise ValueError("La cantidad a quitar debe ser positiva.")
        with self._lock:
            if table_id not in self._tables:
                raise KeyError(f"Mesa desconocida: {table_id}")
            order = self._bottle_orders.setdefault(table_id, {})
            current_qty = order.get(product_id, 0)
            new_qty = max(0, current_qty - quantity)
            if new_qty == 0:
                order.pop(product_id, None)
            else:
                order[product_id] = new_qty
            return self._build_bottle_summary_unlocked(table_id)

    def get_bottle_selection(self, table_id: str) -> BottleSelectionSummary:
        """Consulta el resumen actual de preseleccion de botellas para una mesa (US-015)."""
        with self._lock:
            if table_id not in self._tables:
                raise KeyError(f"Mesa desconocida: {table_id}")
            return self._build_bottle_summary_unlocked(table_id)

    def _build_bottle_summary_unlocked(self, table_id: str) -> BottleSelectionSummary:
        table = self._tables[table_id]
        catalog = self._ensure_bottle_catalog_unlocked()
        order = self._bottle_orders.get(table_id, {})
        lines: list[OrderLine] = []
        total = 0.0
        for prod_id, qty in sorted(order.items()):
            prod = catalog[prod_id]
            sub = round(prod.price * qty, 2)
            lines.append(OrderLine(product=prod, quantity=qty, subtotal=sub))
            total += sub
        total = round(total, 2)
        remaining = round(max(0.0, table.min_spend - total), 2)
        return BottleSelectionSummary(
            table_id=table_id,
            lines=tuple(lines),
            total_amount=total,
            min_spend=table.min_spend,
            meets_minimum=total >= table.min_spend,
            remaining_to_minimum=remaining,
        )
