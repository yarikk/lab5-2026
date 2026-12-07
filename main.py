from src.fleet_manager import FleetManager
from src.ships import CargoShip, CombatShip, ExplorationShip

def main():
    # Створення флоту
    fleet = FleetManager()

    # Створення кораблів
    cargo1 = CargoShip("Зоряний Віз", 100.0, 5000.0, 500)
    combat1 = CombatShip("Грім", 80.0, 8500.0, 15)
    explore1 = ExplorationShip("Далекий Обрій", 120.0, 6200.0, 12.5)

    # Додавання кораблів у флот
    fleet.add_ship(cargo1)
    fleet.add_ship(combat1)
    fleet.add_ship(explore1)

    # Виведення всіх кораблів
    print("=== Всі кораблі у флоті ===")
    for ship in fleet._ships:
        print(f"{ship.name}: {ship.perform_mission()}")
    print()

    # Пошук корабля за назвою
    search_name = "Грім"
    print(f"=== Пошук корабля за назвою '{search_name}' ===")
    found = fleet.find_ship_by_name(search_name)
    if found:
        print(f"Знайдено: {found.name} - {found.perform_mission()}")
    else:
        print("Корабель не знайдено.")
    print()

    # Сортування кораблів за ціною
    print("=== Сортування кораблів за ціною (від дешевих до дорогих) ===")
    sorted_fleet = fleet.sort_ships_by_cost()
    for ship in sorted_fleet:
        print(f"{ship.name} (Ціна: {ship.cost} кр.)")
    print()

if __name__ == "__main__":
    main()