"""Interactive Calculator & Unit Converter (command-line)."""

import math

# All conversion factors live here, so they can be changed in one place.
FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
    "usd_to_inr": 92.35,  # approximate rate, December 2026; not live
}


# Keep asking until the user types a normal (finite) number.
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt).strip())
        except ValueError:
            print("Please enter a number, for example 12 or 3.5.")
            continue
        if math.isfinite(number):  # float() also accepts "nan" and "inf"
            return number
        print("Please enter an ordinary number.")


# Add two numbers.
def add(a, b):
    return a + b


# Subtract the second number from the first.
def subtract(a, b):
    return a - b


# Multiply two numbers.
def multiply(a, b):
    return a * b


# Divide the first number by the second; return None if dividing by zero.
def divide(a, b):
    if b == 0:
        return None
    return a / b


# Convert kilometres to miles.
def km_to_miles(km):
    return km * FACTORS["km_to_miles"]


# Convert a temperature from Celsius to Fahrenheit.
def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


# Convert kilograms to pounds.
def kg_to_pounds(kg):
    return kg * FACTORS["kg_to_pounds"]


# Convert US dollars to Indian rupees.
def usd_to_inr(usd):
    return usd * FACTORS["usd_to_inr"]


# Menu choice -> (symbol, function)
OPERATIONS = {
    "1": ("+", add),
    "2": ("-", subtract),
    "3": ("*", multiply),
    "4": ("/", divide),
}

# Menu choice -> (label, input unit, output unit, function)
CONVERSIONS = {
    "1": ("Kilometres to miles", "km", "miles", km_to_miles),
    "2": ("Celsius to Fahrenheit", "°C", "°F", celsius_to_fahrenheit),
    "3": ("Kilograms to pounds", "kg", "lb", kg_to_pounds),
    "4": ("US dollars to Indian rupees", "USD", "INR", usd_to_inr),
}


# Show a number without unnecessary decimals.
def format_number(number):
    return f"{number:.10g}"


# Ask for two numbers and print the result of one arithmetic operation.
def run_arithmetic(choice):
    symbol, operation = OPERATIONS[choice]
    a = read_number("First number: ")
    b = read_number("Second number: ")
    result = operation(a, b)
    if result is None:
        print("Cannot divide by zero.")
        return
    print(f"Result: {format_number(a)} {symbol} {format_number(b)} "
          f"= {format_number(result)}")


# Show the conversion submenu until the user picks a valid option or goes back.
def run_conversion():
    while True:
        print("\nConvert units")
        for key, (label, *_) in CONVERSIONS.items():
            print(f"  {key}) {label}")
        print("  5) Back")

        choice = input("Choose a conversion: ").strip()
        if choice == "5":
            return
        if choice in CONVERSIONS:
            break
        print("Please pick a number from 1 to 5.")

    _, from_unit, to_unit, convert = CONVERSIONS[choice]
    value = read_number(f"Value in {from_unit}: ")
    print(f"Result: {format_number(value)} {from_unit} "
          f"= {format_number(convert(value))} {to_unit}")


# Print the main menu.
def show_menu():
    print("\n=== Calculator & Unit Converter ===")
    print("1) Add")
    print("2) Subtract")
    print("3) Multiply")
    print("4) Divide")
    print("5) Convert units")
    print("6) Quit")


# Run the menu loop until the user chooses Quit.
def main():
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice in OPERATIONS:
            run_arithmetic(choice)
        elif choice == "5":
            run_conversion()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please pick a number from 1 to 6.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):  # Ctrl+C or end of input
        print("\nGoodbye!")
