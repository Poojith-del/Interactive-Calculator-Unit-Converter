
# Project 01: Interactive Calculator & Unit Converter

CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}

def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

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

def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]

def convert_units():
    while True:
        print("\n--- Unit Converter ---")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose a conversion: ").strip()

        if choice == "1":
            km = read_number("Enter distance in kilometres: ")
            print("Distance in miles:", round(km_to_miles(km), 3))

        elif choice == "2":
            celsius = read_number("Enter temperature in Celsius: ")
            print("Temperature in Fahrenheit:",
                  round(celsius_to_fahrenheit(celsius), 2))

        elif choice == "3":
            kg = read_number("Enter weight in kilograms: ")
            print("Weight in pounds:", round(kg_to_pounds(kg), 3))

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please select from 1 to 4.")

def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Convert Units")
        print("6. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "6":
            print("Thank you for using the calculator. Goodbye!")
            break

        elif choice in ("1", "2", "3", "4"):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))
            elif choice == "2":
                print("Result:", subtract(a, b))
            elif choice == "3":
                print("Result:", multiply(a, b))
            elif choice == "4":
                print("Result:", divide(a, b))

        elif choice == "5":
            convert_units()

        else:
            print("Invalid choice. Please select from 1 to 6.")

if __name__ == "__main__":
    main()