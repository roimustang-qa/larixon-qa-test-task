from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def fill_up(self, liters: int):
        pass

    @abstractmethod
    def drive(self, distance: float):
        pass

    @abstractmethod
    def remaining_fuel(self) -> float:
        pass

# Added the Car class

class Car:
    def __init__(self, fuel_consumption_per_100km: float):
        self.consumption = fuel_consumption_per_100km
        self.fuel = 0.0

    def fill_up(self, amount: float):
        self.fuel += amount

    def drive(self, distance: float):
        needed_fuel = (distance / 100) * self.consumption
        if needed_fuel > self.fuel:
            raise ValueError("Not enough fuel")
        self.fuel -= needed_fuel

    def remaining_fuel(self) -> float:
        return self.fuel

# Added the Track class

class Track:
    def __init__(self, fuel_consumption_per_trailer: float, trailers: int):
        self.consumption = fuel_consumption_per_trailer * trailers
        self.fuel = 0.0

    def fill_up(self, amount: float):
        self.fuel += amount

    def drive(self, distance: float):
        needed_fuel = (distance / 100) * self.consumption
        if needed_fuel > self.fuel:
            raise ValueError("Not enough fuel")
        self.fuel -= needed_fuel

    def remaining_fuel(self) -> float:
        return self.fuel