import unittest
from src.ships import ExplorationShip
from src.fleet_manager import FleetManager

class TestFleetManager(unittest.TestCase):
    def setUp(self):
        # Цей метод запускається перед кожним тестом
        self.fleet = FleetManager()
        self.ship1 = ExplorationShip("Око", 100, 5000, 10.5)
        self.ship2 = ExplorationShip("Зірка", 120, 6000, 15.0)
        self.fleet.add_ship(self.ship1)
        self.fleet.add_ship(self.ship2)

    def test_add_ship(self):
        # Перевіряємо, чи додався корабель
        self.assertEqual(len(self.fleet._ships), 2)

    def test_find_ship_by_name(self):
        # Перевіряємо пошук
        found = self.fleet.find_ship_by_name("Око")
        self.assertIsNotNone(found)
        self.assertEqual(found.name, "Око")
        
        # Перевіряємо, що неіснуючий корабель не знаходиться
        not_found = self.fleet.find_ship_by_name("Неіснуючий")
        self.assertIsNone(not_found)

    def test_sort_ships_by_cost(self):
        # Перевіряємо сортування
        sorted_ships = self.fleet.sort_ships_by_cost()
        self.assertEqual(sorted_ships[0].name, "Око") # 5000 < 6000
        self.assertEqual(sorted_ships[1].name, "Зірка")

if __name__ == '__main__':
    unittest.main()