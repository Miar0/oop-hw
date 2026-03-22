"""
Task 2 — Inheritance
Concepts: super(), method overriding, IS-A relationship, class attributes,
          classmethod, isinstance(), MRO, __str__
"""


class Vehicle:
    total_vehicles = 0  # class attribute — shared across ALL Vehicle instances and subclasses

    def __init__(self, make, model, year):
        """
        Store make, model, year as instance attributes.
        Also increment the class attribute total_vehicles by 1.
        """
        pass  # YOUR CODE HERE

    def get_info(self):
        """Return a string in the format: "2020 Toyota Camry"  (year make model)"""
        pass  # YOUR CODE HERE

    def fuel_type(self):
        """Return the string "unknown"."""
        pass  # YOUR CODE HERE

    def start(self):
        """Return the string "Vehicle starting..."."""
        pass  # YOUR CODE HERE

    @classmethod
    def get_total(cls):
        """Return the current value of total_vehicles."""
        pass  # YOUR CODE HERE

    def __str__(self):
        """Return the same string as get_info()."""
        pass  # YOUR CODE HERE


class Car(Vehicle):
    def __init__(self, make, model, year, num_doors=4):
        """
        Call super().__init__() to reuse Vehicle's init (stores make/model/year
        and increments total_vehicles).
        Then store num_doors as an instance attribute.
        """
        pass  # YOUR CODE HERE

    def fuel_type(self):
        """Override: return "gasoline"."""
        pass  # YOUR CODE HERE

    def start(self):
        """Override: return "Car engine roaring!"."""
        pass  # YOUR CODE HERE

    def honk(self):
        """Return "Beep beep!"."""
        pass  # YOUR CODE HERE


class ElectricCar(Car):
    def __init__(self, make, model, year, battery_capacity, num_doors=4):
        """
        Call super().__init__() to reuse Car's init.
        Then store battery_capacity as an instance attribute (int, in kWh).
        """
        pass  # YOUR CODE HERE

    def fuel_type(self):
        """Override: return "electric"."""
        pass  # YOUR CODE HERE

    def start(self):
        """Override: return "Electric motor humming silently..."."""
        pass  # YOUR CODE HERE

    def charge_status(self):
        """Return a string in the format: "Battery: 75kWh"."""
        pass  # YOUR CODE HERE


class Bicycle(Vehicle):
    def __init__(self, make, model, year, num_gears):
        """
        Call super().__init__() to reuse Vehicle's init.
        Then store num_gears as an instance attribute.
        """
        pass  # YOUR CODE HERE

    def fuel_type(self):
        """Override: return "human-powered"."""
        pass  # YOUR CODE HERE

    def start(self):
        """Override: return "Pedaling away!"."""
        pass  # YOUR CODE HERE

    def get_info(self):
        """
        Override: return a string in the format:
            "2022 Trek Bicycle (21 gears)"
        """
        pass  # YOUR CODE HERE
