import functools
from datetime import datetime
from typing import Callable, Iterator, List
from .exceptions import ParkingFullError, VehicleNotFoundError
from .vehicles import Vehicle


def log_gate_activity(func: Callable) -> Callable:
    """Decorator to log vehicle entry and exit events."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] {func.__name__} triggered")
        return func(*args, **kwargs)
    return wrapper


class InorbitParkingLot:
    """Manages parked vehicles using iterators and generators."""

    def __init__(self, capacity: int) -> None:
        self.location = "Inorbit Mall, Hyderabad"
        self.capacity = capacity
        self._vehicles: List[Vehicle] = []

    # Custom Iterator & Magic Methods
    def __iter__(self) -> Iterator[Vehicle]:
        return iter(self._vehicles)

    def __len__(self) -> int:
        return len(self._vehicles)

    # Generator
    def filter_by_type(self, vehicle_cls: type) -> Iterator[Vehicle]:
        """Lazily yields parked vehicles matching a specific class (e.g., Car)."""
        for v in self._vehicles:
            if isinstance(v, vehicle_cls):
                yield v

    @log_gate_activity
    def park_vehicle(self, vehicle: Vehicle, entry_time: datetime) -> None:
        if len(self._vehicles) >= self.capacity:
            raise ParkingFullError(f"{self.location} parking is full.")
        vehicle.entry_time = entry_time
        self._vehicles.append(vehicle)
        print(f"Parked: {vehicle}")

    @log_gate_activity
    def exit_vehicle(self, plate: str, exit_time: datetime) -> float:
        target = plate.strip().upper()
        for v in self._vehicles:
            if v.plate == target:
                self._vehicles.remove(v)
                hours = (exit_time - v.entry_time).total_seconds() / 3600
                fee = v.calculate_fee(hours)  # Polymorphic method call
                print(f"Exited: {v} | Total Fee: ₹{fee}")
                return fee
        raise VehicleNotFoundError(f"Vehicle '{target}' not found.")