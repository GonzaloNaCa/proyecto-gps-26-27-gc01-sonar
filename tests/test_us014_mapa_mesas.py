"""Pruebas unitarias para US-014: Visualizar mapa interactivo de mesas."""
from concurrent.futures import ThreadPoolExecutor

from nightshift.vip import TableStatus, VipService


def test_table_map_and_details() -> None:
    service = VipService()
    snapshot = service.get_table_map()

    assert snapshot.is_confirmed is True
    assert len(snapshot.tables) == 4
    details = service.get_table_details("VIP-A1")
    assert details is not None
    assert details.min_spend == 250.0
    assert details.max_people == 6
    assert details.status == TableStatus.FREE

    unconfirmed = service.get_table_map(is_confirmed=False)
    assert unconfirmed.is_confirmed is False


def test_concurrent_table_reservation_allows_only_one_winner() -> None:
    service = VipService()
    users = [f"SYN-USR-{i:03d}" for i in range(1, 9)]

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda uid: service.reserve_table("VIP-A1", uid), users))

    winners = [r for r in results if r.success]
    losers = [r for r in results if not r.success]
    assert len(winners) == 1
    assert len(losers) == 7
