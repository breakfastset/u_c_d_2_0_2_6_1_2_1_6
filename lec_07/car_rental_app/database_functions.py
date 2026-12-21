FILENAME = "cars.txt"


def read_availability():
    """Read from database and return availability."""
    car_fleet = []
    in_file = open(FILENAME, "r")
    for line in in_file:
        car = line.split(",")     # convert line into a list
        car[-1] = int(car[-1])    # convert availability to int
        car_fleet.append(car)     # add the list (car) to the outer_list
    in_file.close()
    return car_fleet


def save_availability(car_fleet):
    """Save updated car fleet to database."""
    out_file = open(FILENAME, "w")
    for car in car_fleet:
        car[-1] = str(car[-1])   # convert back to string to use join()
        line = ",".join(car)    # convert the list into a line with fields delimiter ,
        out_file.write(line + "\n")

    out_file.close()
