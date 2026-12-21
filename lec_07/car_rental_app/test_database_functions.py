from database_functions import *

# Expected list of lists:
# [ ['BYD', 'Sealion', 'B', 6], ['Toyota', 'Harrier', 'B', 7] .... ]

def main():
    """Test file for all functions in the module."""
    car_fleet = read_availability()
    print(car_fleet)

    first_car = car_fleet[0]
    first_car[-1] += 1

    print("--- After +1 to first car")
    print(car_fleet)

    save_availability(car_fleet)
    print("--- File saved ---")

main()