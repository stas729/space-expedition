from resources import CargoHold


class SpaceShip:
    ships_created: int = 0
    fuel_per_travel: int = 15

    def __init__(self, name: str, max_hp: int, max_fuel: int, capacity: int) -> None:
        self.name = name
        self.max_hp = max_hp
        self.max_fuel = max_fuel
        self._hp = max_hp
        self._fuel = max_fuel
        self._capacity = capacity
        self.cargo_hold = CargoHold(capacity)
        SpaceShip.ships_created += 1

    @property
    def hp(self) -> int:
        return self._hp

    @hp.setter
    def hp(self, value: int) -> None:
        self._hp = max(0, min(self.max_hp, value))

    @property
    def fuel(self) -> int:
        return self._fuel

    @fuel.setter
    def fuel(self, value: int) -> None:
        self._fuel = max(0, min(self.max_fuel, value))

    @property
    def capacity(self) -> int:
        return self._capacity

    @capacity.setter
    def capacity(self, value: int) -> None:
        self._capacity = max(0, value)
        self.cargo_hold.capacity = self._capacity

    def travel(self) -> bool:
        if self.fuel < self.fuel_per_travel:
            return False
        self.fuel -= self.fuel_per_travel
        return True

    def take_damage(self, amount: int) -> None:
        self.hp -= max(0, amount)

    def repair(self, amount: int) -> None:
        self.hp += max(0, amount)

    def refuel(self, amount: int) -> None:
        self.fuel += max(0, amount)

    def is_operational(self) -> bool:
        return self.hp > 0

    def special(self, research_points: int) -> tuple[str, int]:
        return "No special ability.", research_points

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__} '{self.name}' | "
            f"HP: {self.hp}/{self.max_hp} | Fuel: {self.fuel}/{self.max_fuel} | "
            f"Cargo: {self.cargo_hold.get_total_weight()}/{self.capacity}"
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(name={self.name!r}, hp={self.hp}, "
            f"fuel={self.fuel}, capacity={self.capacity})"
        )


class Scout(SpaceShip):
    fuel_per_travel = 10

    def __init__(self, name: str) -> None:
        super().__init__(name=name, max_hp=80, max_fuel=150, capacity=50)

    def special(self, research_points: int) -> tuple[str, int]:
        before = self.fuel
        self.refuel(15)
        return f"Refueled +{self.fuel - before} fuel.", research_points


class CargoShip(SpaceShip):
    fuel_per_travel = 20

    def __init__(self, name: str) -> None:
        super().__init__(name=name, max_hp=150, max_fuel=100, capacity=200)

    def special(self, research_points: int) -> tuple[str, int]:
        self.capacity += 10
        return "Cargo capacity increased by +10.", research_points


class ResearchShip(SpaceShip):
    fuel_per_travel = 15

    def __init__(self, name: str) -> None:
        super().__init__(name=name, max_hp=100, max_fuel=120, capacity=100)

    def special(self, research_points: int) -> tuple[str, int]:
        bonus = 20
        return f"Earned +{bonus} bonus research points.", research_points + bonus


SHIP_TYPES: dict[str, type[SpaceShip]] = {
    "1": Scout,
    "2": CargoShip,
    "3": ResearchShip,
}


def create_ship(choice: str, name: str) -> SpaceShip:
    ship_cls = SHIP_TYPES.get(choice, Scout)
    return ship_cls(name)