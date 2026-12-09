
"""
Interactive Calculator & Unit Converter
Project 01 - Python Programming

A beginner-friendly command-line program for arithmetic,
unit conversions and currency conversions.
"""

# Conversion factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}

# Sample currency rates (not live rates)
CURRENCY_TO_INR = {
    "INR": 1.0,
    "USD": 83.0,
    "EUR": 90.0,
    "GBP": 105.0,
}


# Read a number safely
def read_number(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def miles_to_km(miles):
    return miles / CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


def pounds_to_kg(pounds):
    return pounds / CONVERSION_FACTORS["kg_to_pounds"]


# Currency converter
def convert_currency(amount, from_currency, to_currency):
    if from_currency not in CURRENCY_TO_INR:
        return None

    if to_currency not in CURRENCY_TO_INR:
        return None

    amount_in_inr = amount * CURRENCY_TO_INR[from_currency]
    return amount_in_inr / CURRENCY_TO_INR[to_currency]


# Conversion menu
def conversion_menu():
    while True:
        print("\n--- CONVERSION MENU ---")
        print("1. Kilometres to Miles")
        print("2. Miles to Kilometres")
        print("3. Celsius to Fahrenheit")
        print("4. Fahrenheit to Celsius")
        print("5. Kilograms to Pounds")
        print("6. Pounds to Kilograms")
        print("7. Currency Converter")
        print("8. Back to Main Menu")

        choice = input("Choose a conversion: ").strip()

        if choice == "1":
            value = read_number("Enter kilometres: ")
            print("Result:", km_to_miles(value), "miles")

        elif choice == "2":
            value = read_number("Enter miles: ")
            print("Result:", miles_to_km(value), "km")

        elif choice == "3":
            value = read_number("Enter Celsius: ")
            print("Result:", celsius_to_fahrenheit(value), "F")

        elif choice == "4":
            value = read_number("Enter Fahrenheit: ")
            print("Result:", fahrenheit_to_celsius(value), "C")

        elif choice == "5":
            value = read_number("Enter kilograms: ")
            print("Result:", kg_to_pounds(value), "pounds")

        elif choice == "6":
            value = read_number("Enter pounds: ")
            print("Result:", pounds_to_kg(value), "kg")

        elif choice == "7":
            print("Available currencies: INR, USD, EUR, GBP")

            from_currency = input("Convert from: ").strip().upper()
            to_currency = input("Convert to: ").strip().upper()
            amount = read_number("Enter amount: ")

            result = convert_currency(
                amount, from_currency, to_currency
            )

            if result is None:
                print("Unsupported currency!")
            else:
                print(
                    f"Result: {result:.2f} {to_currency}"
                )
                print("Note: Sample exchange rates are used.")

        elif choice == "8":
            break

        else:
            print("Invalid choice! Choose from 1 to 8.")


# Main calculator menu
def main():
    while True:
        print("\n========== INTERACTIVE CALCULATOR ==========")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Convert Units / Currency")
        print("6. Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Thank you for using the calculator. Goodbye!")
            break

        elif choice in ("1", "2", "3", "4"):

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                result = add(a, b)

            elif choice == "2":
                result = subtract(a, b)

            elif choice == "3":
                result = multiply(a, b)

            else:
                result = divide(a, b)

            print("Result:", result)

        elif choice == "5":
            conversion_menu()

        else:
            print("Invalid choice! Please select 1 to 6.")


# Start the program
if __name__ == "__main__":
    main()

