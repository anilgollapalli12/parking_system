from abc import ABC, abstractmethod
from datetime import datetime
from typing import Optional


class Vehicle(ABC):
    """Abstract base class demonstrating abstraction and encapsulation."""

    def __init__(self, plate: str) -> None:
        self._plate = plate.strip().upper()
        self.entry_time: Optional[datetime] = None

    @property
    def plate(self) -> str:
        return self._plate

    @abstractmethod
    def calculate_fee(self, hours: float) -> float:
        pass

    def __str__(self) -> str:
        return f"{self.__class__.__name__} ({self.plate})"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Vehicle) and self.plate == other.plate


class Bike(Vehicle):
    def calculate_fee(self, hours: float) -> float:
        return round(max(1.0, hours) * 20.0, 2)  # ₹20/hr


class Car(Vehicle):
    def calculate_fee(self, hours: float) -> float:
        return round(max(1.0, hours) * 40.0, 2)  # ₹40/hr


class SUV(Vehicle):
    def calculate_fee(self, hours: float) -> float:
        return round(max(1.0, hours) * 60.0, 2)  # ₹60/hr


class EVCar(Car):
    """Inherits Car's base rate and adds a flat ₹30 charging fee."""

    def calculate_fee(self, hours: float) -> float:
        return super().calculate_fee(hours) + 30.0