"""
Task 2 — Inheritance
Concepts: super(), method overriding, IS-A relationship, class attributes,
          classmethod, isinstance(), MRO, __str__
"""


class Vehicle:
    total_vehicles = 0  # class attribute — shared across ALL Vehicle instances and subclasses

    @staticmethod
    def _validate_str(name: str, val: object) -> str:
        if not isinstance(val, str):
            raise TypeError(f"{name} must be a string")
        return val

    @staticmethod
    def _validate_int(name: str, val: object) -> int:
        if not isinstance(val, int):
            raise TypeError(f"{name} must be a integer")
        return val

    def __init__(self, make: str, model: str, year: int) -> None:
        """
        Store make, model, year as instance attributes.
        Also increment the class attribute total_vehicles by 1.
        """
        self._validate_str("Make", make)
        self._validate_str("Model", model)
        self._validate_int("Year", year)

        self.make: str = make
        self.model: str = model
        self.year: int = year

        Vehicle.total_vehicles += 1

    def get_info(self) -> str:
        """Return a string in the format: "2020 Toyota Camry"  (year make model)"""
        return f"{self.year} {self.make} {self.model}"

    def fuel_type(self) -> str:
        """Return the string "unknown"."""
        return "unknown"

    def start(self) -> str:
        """Return the string "Vehicle starting..."."""
        return "Vehicle starting..."

    @classmethod
    def get_total(cls) -> int:
        """Return the current value of total_vehicles."""
        return cls.total_vehicles

    def __str__(self) -> str:
        """Return the same string as get_info()."""
        return self.get_info()


class Car(Vehicle):
    def __init__(self, make: str, model: str, year: int, num_doors: int = 4) -> None:
        """
        Call super().__init__() to reuse Vehicle's init (stores make/model/year
        and increments total_vehicles).
        Then store num_doors as an instance attribute.
        """
        super().__init__(make, model, year)
        self._validate_int("Number of doors", num_doors)

        self.num_doors: int = num_doors

    def fuel_type(self) -> str:
        """Override: return "gasoline"."""
        return "gasoline"

    def start(self) -> str:
        """Override: return "Car engine roaring!"."""
        return "Car engine roaring!"

    def honk(self) -> str:
        """Return "Beep beep!"."""
        return "Beep beep!"


class ElectricCar(Car):
    def __init__(self, make: str, model: str, year: int, battery_capacity: int, num_doors: int = 4) -> None:
        """
        Call super().__init__() to reuse Car's init.
        Then store battery_capacity as an instance attribute (int, in kWh).
        """
        super().__init__(make, model, year, num_doors)
        self._validate_int("Battery capacity", battery_capacity)

        self.battery_capacity: int = battery_capacity


    def fuel_type(self) -> str:
        """Override: return "electric"."""
        return "electric"

    def start(self) -> str:
        """Override: return "Electric motor humming silently..."."""
        return "Electric motor humming silently..."

    def charge_status(self) -> str:
        """Return a string in the format: "Battery: 75kWh"."""
        return f"Battery: {self.battery_capacity}kWh"


class Bicycle(Vehicle):
    def __init__(self, make: str, model: str, year: int, num_gears: int) -> None:
        """
        Call super().__init__() to reuse Vehicle's init.
        Then store num_gears as an instance attribute.
        """
        super().__init__(make, model, year)
        self._validate_int("Number of gears", num_gears)

        self.num_gears: int = num_gears


    def fuel_type(self) -> str:
        """Override: return "human-powered"."""
        return "human-powered"

    def start(self) -> str:
        """Override: return "Pedaling away!"."""
        return "Pedaling away!"

    def get_info(self) -> str:
        """
        Override: return a string in the format:
            "2022 Trek Bicycle (21 gears)"
        """
        return f"{self.year} {self.make} Bicycle ({self.num_gears} gears)"
