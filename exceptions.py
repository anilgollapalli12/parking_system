class ParkingError(Exception):
    """Base exception for parking operations."""
    pass


class ParkingFullError(ParkingError):
    """Raised when Inorbit Mall parking reaches capacity."""
    pass


class VehicleNotFoundError(ParkingError):
    """Raised when a vehicle is not found during exit."""
    pass