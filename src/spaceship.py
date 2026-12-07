from abc import ABC, abstractmethod


class SpaceShip(ABC):
    def __init__(self, name: str, fuel: float, cost: float):
        self._name = name
        self.fuel = fuel
        self._cost = cost

    @property
    def name(self) -> str:
        return self._name

    @property
    def fuel(self) -> float:
        return self._fuel

    @fuel.setter
    def fuel(self, value: float):
        if value < 0:
            raise ValueError("Паливо не може бути від'ємним")
        self._fuel = value

    @property
    def cost(self) -> float:
        return self._cost

    @abstractmethod
    def perform_mission(self) -> str:
        pass

    def __str__(self) -> str:
        return f"{self.__class__.__name__} '{self._name}' (Паливо: {self._fuel}, Вартість: {self._cost})"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self._name!r}, fuel={self._fuel}, cost={self._cost})"