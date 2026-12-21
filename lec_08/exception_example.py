
try:
    number = int(input("Number? "))
    divisor = int(input("Divisor? "))
    result = number / divisor
    print(f"Result is {result}")
except ValueError:
    print("Input must be int!")
except ZeroDivisionError:
    print("Divisor cannot be 0!")
except:  # everything else
    print("Something else went wrong!")

print("-- End of Program --")