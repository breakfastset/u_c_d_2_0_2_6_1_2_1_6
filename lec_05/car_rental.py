MENU="""Welcome to Minimal Car Rental
1. Rent Car
2. Return Car
3. Read T & C
4. Quit
Choice? """

FILENAME = "cars.txt"

def read_availability():
    """Read from database and return availability."""
    in_file = open(FILENAME, "r")
    availability = int(in_file.readline())
    in_file.close()
    return availability


def save_availability(availability):
    """Save updated availability to database."""
    out_file = open(FILENAME, "w")
    out_file.write(f"{availability}\n")
    out_file.close()


def rent_car(availability):
    """Update availability if > 0."""
    if availability > 0:
        availability -= 1
        print("Your car is available at checkout.")
    else:
        print("Sorry, no cars available.")
    return availability


def return_car(availability):
    """Increase car availability."""
    availability += 1
    print("Thank you for returning the car.")
    return availability


def main():
    """Start of car rental program."""
    availability = read_availability()
    print("(DEBUG) Num of cars:", availability)
    choice = input(MENU)
    if choice == "1":
        print("1. Rent Car")
        availability = rent_car(availability)
    elif choice == "2":
        print("2. Return Car")
        availability = return_car(availability)
    elif choice == "3":
        print("3. Terms and Conditions")
    elif choice == "4":
        print("Bye bye!")
    else:
        print("Please enter a valid option (1 to 4).")

    save_availability(availability)
    print("--- Minimal Car Database Updated! ---")

main()   # call main()