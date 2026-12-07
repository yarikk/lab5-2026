class FleetManager:
    def __init__(self):
        self._ships = []

    def add_ship(self, ship):
        self._ships.append(ship)

    # Твої методи пошуку та сортування:
    def find_ship_by_name(self, name: str):
        for ship in self._ships:
            if ship.name.lower() == name.lower():
                return ship
        return None

    def sort_ships_by_cost(self, reverse=False):
        return sorted(self._ships, key=lambda ship: ship.cost, reverse=reverse)