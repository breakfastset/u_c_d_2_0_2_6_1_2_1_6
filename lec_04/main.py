from my_maths_functions import *

def print_sphere_report(radius, area, volume):
    """Print the volume and area of a sphere in a nice report."""
    print(f"Area of sphere of radius {radius} is:  {area:.2f}")
    print(f"Volume of sphere of radius {radius} is:  {volume:.2f}")

def main():
    """Start of program."""
    area_of_sphere = sphere_area(10)
    volume_of_sphere = sphere_volume(10)
    print_sphere_report(10, area_of_sphere, volume_of_sphere)

    area_of_sphere_2 = sphere_area(18)
    volume_of_sphere_2 = sphere_volume(18)
    print_sphere_report(18, area_of_sphere_2, volume_of_sphere_2)

main()  # Call main() to begin