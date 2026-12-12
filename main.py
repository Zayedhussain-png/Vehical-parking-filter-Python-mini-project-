"""Main menu for the Parking Vehicle Entry Filter project."""

from filters import (
    load_vehicles,
    display_vehicles,
    filter_by_type,
    filter_by_time,
    filter_by_type_and_time
)


def get_time_input(message):
    """Ask for a time in 24-hour HH:MM format and validate it."""
    from datetime import datetime

    value = input(message).strip()
    try:
        datetime.strptime(value, "%H:%M")
    except ValueError:
        raise ValueError("Enter a valid time in HH:MM format, for example 09:30.")
    return value


def main():
    print("=" * 52)
    print("       PARKING VEHICLE ENTRY FILTER")
    print("=" * 52)

    try:
        vehicles = load_vehicles()
    except FileNotFoundError as error:
        print(f"\nError: {error}")
        return

    print(f"Loaded {len(vehicles)} vehicle records successfully.")

    while True:
        print("\nMAIN MENU")
        print("1. Filter by vehicle type")
        print("2. Filter by entry time")
        print("3. Filter by vehicle type and entry time")
        print("4. Display all vehicles")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        try:
            if choice == "1":
                vehicle_type = input("Enter vehicle type (CAR/BIKE): ")
                result = filter_by_type(vehicles, vehicle_type)
                display_vehicles(result)

            elif choice == "2":
                start_time = get_time_input("Enter start time (HH:MM): ")
                end_time = get_time_input("Enter end time (HH:MM): ")
                result = filter_by_time(vehicles, start_time, end_time)
                display_vehicles(result)

            elif choice == "3":
                vehicle_type = input("Enter vehicle type (CAR/BIKE): ")
                start_time = get_time_input("Enter start time (HH:MM): ")
                end_time = get_time_input("Enter end time (HH:MM): ")
                result = filter_by_type_and_time(
                    vehicles, vehicle_type, start_time, end_time
                )
                display_vehicles(result)

            elif choice == "4":
                display_vehicles(vehicles)

            elif choice == "5":
                print("\nThank you for using the Parking Vehicle Entry Filter.")
                break

            else:
                print("\nInvalid menu choice. Please enter a number from 1 to 5.")

        except ValueError as error:
            print(f"\nInvalid input: {error}")
        except Exception as error:
            # Final safety net so an unexpected input-related issue is reported.
            print(f"\nSomething went wrong: {error}")


if __name__ == "__main__":
    main()
