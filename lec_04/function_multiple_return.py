def divide(number, divisor):
    """Divide a number by its divisor and return quotient and remainder."""
    quotient = number // divisor    # integer division
    remainder = number % divisor
    return quotient, remainder

def main():
    """Start of program."""
    number = 100
    divisor = 13
    result, remainder = divide(number, divisor)
    print(f"{number} divided by {divisor} is {result} remainder {remainder}")

main()