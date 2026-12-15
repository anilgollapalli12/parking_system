from datetime import datetime, timedelta
from parking_system.exceptions import ParkingError
from parking_system.parking import InorbitParkingLot
from parking_system.vehicles import Bike, Car, EVCar, SUV


def main() -> None:
    lot = InorbitParkingLot(capacity=4)
    entry = datetime(2026, 12, 15, 11, 0)

    # 1. Park 4 different vehicle types
    lot.park_vehicle(Bike("TG07-AB-1234"), entry)
    lot.park_vehicle(Car("TS08-CD-5678"), entry)
    lot.park_vehicle(SUV("TG09-XY-4321"), entry)
    lot.park_vehicle(EVCar("TS07-EV-9999"), entry)

    # 2. Exception handling (5th vehicle triggers ParkingFullError)
    try:
        lot.park_vehicle(Car("TG09-EF-9999"), entry)
    except ParkingError as err:
        print(f"Error handled: {err}")

    # 3. Custom Iterator (__iter__)
    print(f"\nParked Vehicles ({len(lot)}/{lot.capacity}):")
    for v in lot:
        print(f" - {v}")

    # 4. Generator (filter_by_type includes EVCar since EVCar inherits from Car)
    cars_only = list(lot.filter_by_type(Car))
    print(f"\nAll Cars (including EV): {[str(c) for c in cars_only]}")

    # 5. Exit & Polymorphic Billing
    print("\nProcessing Exits:")
    exit_time = entry + timedelta(hours=2)
    lot.exit_vehicle("TG07-AB-1234", exit_time)  # ₹40.0
    lot.exit_vehicle("TS08-CD-5678", exit_time)  # ₹80.0
    lot.exit_vehicle("TG09-XY-4321", exit_time)  # ₹120.0
    lot.exit_vehicle("TS07-EV-9999", exit_time)  # ₹110.0 (₹80 + ₹30 EV fee)


if __name__ == "__main__":
    main()