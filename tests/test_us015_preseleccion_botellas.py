"""Pruebas unitarias para US-015: Preseleccionar botellas (Simulacion)."""
from nightshift.vip import VipService


def test_add_and_remove_bottles_updates_total_and_minimum_spend() -> None:
    service = VipService()
    catalog = service.list_bottle_catalog()
    assert len(catalog) >= 3

    # VIP-A1 tiene gasto minimo de 250 EUR
    after_one = service.add_bottle("VIP-A1", "BOT-01", quantity=1)
    assert after_one.total_amount == 120.0
    assert after_one.meets_minimum is False
    assert after_one.remaining_to_minimum == 130.0

    after_two = service.add_bottle("VIP-A1", "BOT-03", quantity=1)
    assert after_two.total_amount == 280.0
    assert after_two.meets_minimum is True
    assert after_two.remaining_to_minimum == 0.0

    after_remove = service.remove_bottle("VIP-A1", "BOT-03", quantity=1)
    assert after_remove.total_amount == 120.0
    assert after_remove.meets_minimum is False
