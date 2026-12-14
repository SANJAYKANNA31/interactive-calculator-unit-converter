"""A beginner-friendly calculator and unit/currency converter."""


# Illustrative fixed rates: units of each currency per 1 USD.
# These are not live exchange rates.
CURRENCY_RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "INR": 83.0,
}


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def calculate():
    """Perform one basic arithmetic operation."""
    first_number = get_number("Enter the first number: ")
    second_number = get_number("Enter the second number: ")
    while True:
        operation = input("Choose an operation (+, -, *, /): ").strip()
        if operation in ("+", "-", "*", "/"):
            break
        print("Please choose +, -, *, or /.")

    if operation == "+":
        result = first_number + second_number
    elif operation == "-":
        result = first_number - second_number
    elif operation == "*":
        result = first_number * second_number
    elif operation == "/":
        if second_number == 0:
            print("You cannot divide by zero.")
            return
        result = first_number / second_number
    else:
        print("That operation is not supported.")
        return

    print("Result:", result)


def convert_units():
    """Convert between the supported distance and temperature units."""
    print("\n1. Kilometers to miles")
    print("2. Celsius to Fahrenheit")
    while True:
        choice = input("Choose a conversion: ").strip()
        if choice in ("1", "2"):
            break
        print("Please choose 1 or 2.")

    value = get_number("Enter the value to convert: ")

    if choice == "1":
        print(f"{value} km = {value * 0.621371:.2f} miles")
    elif choice == "2":
        print(f"{value} C = {(value * 9 / 5) + 32:.2f} F")


def convert_currency():
    """Convert using the illustrative fixed rates in CURRENCY_RATES."""
    print("Supported currencies:", ", ".join(CURRENCY_RATES))
    while True:
        source = input("Convert from (for example, USD): ").strip().upper()
        if source in CURRENCY_RATES:
            break
        print("That currency is not supported. Please try again.")

    while True:
        target = input("Convert to (for example, EUR): ").strip().upper()
        if target in CURRENCY_RATES:
            break
        print("That currency is not supported. Please try again.")

    amount = get_number(f"Enter the amount in {source}: ")
    amount_in_usd = amount / CURRENCY_RATES[source]
    converted_amount = amount_in_usd * CURRENCY_RATES[target]
    print(f"{amount:.2f} {source} = {converted_amount:.2f} {target}")
    print("Note: These are illustrative fixed rates, not live exchange rates.")


def main():
    """Show the menu until the user chooses to exit."""
    while True:
        print("\n=== Interactive Calculator & Unit Converter ===")
        print("1. Basic arithmetic")
        print("2. Unit conversion")
        print("3. Currency conversion")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            calculate()
        elif choice == "2":
            convert_units()
        elif choice == "3":
            convert_currency()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose a valid option from 1 to 4.")


if __name__ == "__main__":
    main()
