from database_functions import *

MENU="""--------------------------------
  Welcome to Minimal Car Rental
--------------------------------
1. Rent Car
2. Return Car
3. Read T & C
4. Quit
Choice? """

TERMS_FILENAME = "terms.txt"


def display_cars(car_fleet):
    """Display cars in a nicely formatted table."""
    print("No.  Make            Model      Class  Qty")
    print("---  -------------   ---------  -----  ---")
    for i in range(len(car_fleet)):
        make = car_fleet[i][0]
        model = car_fleet[i][1]
        car_class = car_fleet[i][2]
        availability = car_fleet[i][3]
        print(f"{i:2}.  {make:13}   {model:9}  {car_class:5}  {availability:3}")


def get_car_choice(message, minimum, maximum):
    """Return choice if within range."""
    valid_input = False
    while not valid_input:
        try:
            choice = int(input(message))
            if choice < minimum or choice > maximum:
                print(f"Please enter a valid choice from {minimum} to {maximum}.")
            else:
                valid_input = True
        except ValueError:
            print("Please key in an integer!")
    return choice


def rent_car(car_fleet):
    """Update availability if > 0."""
    # 1. display the list of cars
    display_cars(car_fleet)

    # 2. ask for choice of cars
    car_choice = get_car_choice("Choose car: ", 0, len(car_fleet) - 1)

    # 3. update the availability of chosen car
    chosen_car = car_fleet[car_choice]
    if chosen_car[-1] > 0:
        chosen_car[-1] -= 1
        print("Your car is available at checkout.")
    else:
        print("Sorry, no cars of your choice available.")
    return car_fleet

def return_car(car_fleet):
    """Increase car availability of chosen car."""
    # 1. display the list of cars
    display_cars(car_fleet)

    # 2. ask for choice of cars
    car_choice = get_car_choice("Choose car: ", 0, len(car_fleet) - 1)

    # 3. update the availability of chosen car
    chosen_car = car_fleet[car_choice]
    chosen_car[-1] += 1

    print("Thank you for returning the car.")
    return car_fleet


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
    car_fleet = read_availability()
    print("(DEBUG) Num of cars:", car_fleet)
    choice = input(MENU)          # 1 . prime the loop

    while choice != "4":          # 2. while condition, exit condition is 4
        if choice == "1":         # 3. body of statements
            print("1. Rent Car")
            car_fleet = rent_car(car_fleet)
        elif choice == "2":
            print("2. Return Car")
            car_fleet = return_car(car_fleet)
        elif choice == "3":
            print("3. Terms and Conditions")
            read_terms_conditions()
        else:
            print("Please enter a valid option (1 to 4).")

        choice = input(MENU)      # 4. ask the user again to alter condition at 2.

    save_availability(car_fleet)
    print("--- Minimal Car Database Updated! ---")
    print("~~ Thank you for using our application! ~~")

main()   # call main()