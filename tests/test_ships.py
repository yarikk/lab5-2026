import unittest
from src.ships import CargoShip, CombatShip


class TestShips(unittest.TestCase):
    def setUp(self):
        self.cargo = CargoShip("Atlas", 500.0, 10000.0, 200)
        self.combat = CombatShip("Valkyrie", 300.0, 15000.0, 85)

    def test_encapsulation_fuel_validation(self):
        with self.assertRaises(ValueError):
            self.cargo.fuel = -50

    def test_polymorphism_mission(self):
        self.assertIn("200 тонн", self.cargo.perform_mission())
        self.assertIn("85", self.combat.perform_mission())

    def test_str_and_repr(self):
        self.assertIn("Atlas", str(self.cargo))
        self.assertIn("CargoShip(name='Atlas'", repr(self.cargo))


if __name__ == "__main__":
    unittest.main()