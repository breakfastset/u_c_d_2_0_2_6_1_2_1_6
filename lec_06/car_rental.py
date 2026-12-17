MENU="""Welcome to Minimal Car Rental
1. Rent Car
2. Return Car
3. Read T & C
4. Quit
Choice? """

FILENAME = "cars.txt"
TERMS_FILENAME = "terms.txt"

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


def read_terms_conditions():
    """Allow the user to read T&C with ease."""
    in_file = open(TERMS_FILENAME, "r")
    line_count = 0                         # track number of lines
    for line in in_file.readlines():
        print(line.strip())
        line_count += 1
        if line_count % 10 == 0:           # each page is 10 lines long
            dummy = input("--- Enter for more ---")   # user entry to continue
    in_file.close()


def main():
    """Start of car rental program."""
    availability = read_availability()
    print("(DEBUG) Num of cars:", availability)
    choice = input(MENU)          # 1 . prime the loop

    while choice != "4":          # 2. while condition, exit condition is 4
        if choice == "1":         # 3. body of statements
            print("1. Rent Car")
            availability = rent_car(availability)
        elif choice == "2":
            print("2. Return Car")
            availability = return_car(availability)
        elif choice == "3":
            print("3. Terms and Conditions")
            read_terms_conditions()
        else:
            print("Please enter a valid option (1 to 4).")

        choice = input(MENU)      # 4. ask the user again to alter condition at 2.

    save_availability(availability)
    print("--- Minimal Car Database Updated! ---")
    print("~~ Thank you for using our application! ~~")

main()   # call main()