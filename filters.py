"""Filtering functions for the Parking Vehicle Entry Filter project."""

from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).with_name("parking.txt")


def load_vehicles():
    """Read vehicle records from parking.txt and return a list of dictionaries."""
    vehicles = []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                # Ignore blank lines and comments.
                if not line or line.startswith("#"):
                    continue

                parts = line.split("|")
                if len(parts) != 4:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                vehicle_id, vehicle_number, vehicle_type, entry_time = parts
                vehicle_type = vehicle_type.strip().upper()
                entry_time = entry_time.strip()

                if vehicle_type not in ("CAR", "BIKE"):
                    print(f"Skipping invalid vehicle type on line {line_number}.")
                    continue

                try:
                    datetime.strptime(entry_time, "%H:%M")
                except ValueError:
                    print(f"Skipping invalid entry time on line {line_number}.")
                    continue

                vehicles.append({
                    "vehicle_id": vehicle_id.strip(),
                    "vehicle_number": vehicle_number.strip(),
                    "vehicle_type": vehicle_type,
                    "entry_time": entry_time
                })

    except FileNotFoundError:
        raise FileNotFoundError(
            "parking.txt was not found. Keep it in the same folder as main.py."
        )

    return vehicles


def display_vehicles(vehicles):
    """Display matching vehicle records and their total count."""
    if not vehicles:
        print("\nNo matching vehicle records found.")
        print("Number of results: 0")
        return

    print("\n{:<10} {:<16} {:<12} {:<12}".format(
        "ID", "VEHICLE NUMBER", "TYPE", "ENTRY TIME"
    ))
    print("-" * 52)

    for vehicle in vehicles:
        print("{:<10} {:<16} {:<12} {:<12}".format(
            vehicle["vehicle_id"],
            vehicle["vehicle_number"],
            vehicle["vehicle_type"],
            vehicle["entry_time"]
        ))

    print("-" * 52)
    print(f"Number of results: {len(vehicles)}")


def filter_by_type(vehicles, vehicle_type):
    """Return vehicles matching CAR or BIKE using filter() and lambda."""
    vehicle_type = vehicle_type.strip().upper()

    if vehicle_type not in ("CAR", "BIKE"):
        raise ValueError("Vehicle type must be CAR or BIKE.")

    return list(filter(
        lambda vehicle: vehicle["vehicle_type"] == vehicle_type,
        vehicles
    ))


def time_is_in_range(entry_time, start_time, end_time):
    """Check an inclusive time range; also supports ranges crossing midnight."""
    entry = datetime.strptime(entry_time, "%H:%M").time()
    start = datetime.strptime(start_time, "%H:%M").time()
    end = datetime.strptime(end_time, "%H:%M").time()

    if start <= end:
        return start <= entry <= end

    # Example: 22:00 to 02:00 includes late night and early morning.
    return entry >= start or entry <= end


def filter_by_time(vehicles, start_time, end_time):
    """Return vehicles whose entry time is inside the selected time range."""
    # Validate the user's time inputs.
    datetime.strptime(start_time, "%H:%M")
    datetime.strptime(end_time, "%H:%M")

    return [
        vehicle for vehicle in vehicles
        if time_is_in_range(vehicle["entry_time"], start_time, end_time)
    ]


def filter_by_type_and_time(vehicles, vehicle_type, start_time, end_time):
    """Return records that match BOTH vehicle type AND entry time."""
    matching_type = filter_by_type(vehicles, vehicle_type)

    return [
        vehicle for vehicle in matching_type
        if time_is_in_range(vehicle["entry_time"], start_time, end_time)
    ]
