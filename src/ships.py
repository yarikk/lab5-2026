from src.spaceship import SpaceShip


class CargoShip(SpaceShip):
    def __init__(self, name: str, fuel: float, cost: float, cargo_capacity: int):
        super().__init__(name, fuel, cost)
        self._cargo_capacity = cargo_capacity

    @property
    def cargo_capacity(self) -> int:
        return self._cargo_capacity

    def perform_mission(self) -> str:
        return f"Вантажний корабель '{self.name}' перевозить {self._cargo_capacity} тонн вантажу."


class CombatShip(SpaceShip):
    def __init__(self, name: str, fuel: float, cost: float, firepower: int):
        super().__init__(name, fuel, cost)
        self._firepower = firepower

    @property
    def firepower(self) -> int:
        return self._firepower

    def perform_mission(self) -> str:
        return f"Бойовий корабель '{self.name}' патрулює сектор (вогнева міць: {self._firepower})."