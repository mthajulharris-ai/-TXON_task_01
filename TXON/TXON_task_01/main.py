# TXON INTERNSHIP - TASK 01
# Command-Line Calculator & Unit Converter

def calculator():
    print("\n--- BASIC CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    try:
        choice = input("Choose operation: ")
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = num1 + num2
        elif choice == "2":
            result = num1 - num2
        elif choice == "3":
            result = num1 * num2
        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero!")
                return
            result = num1 / num2
        else:
            print("Invalid choice!")
            return

        print("Result:", result)

    except ValueError:
        print("Please enter valid numbers!")


def temperature_converter():
    print("\n--- TEMPERATURE CONVERTER ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")

    try:
        choice = input("Choose conversion: ")
        temp = float(input("Enter temperature: "))

        if choice == "1":
            print("Fahrenheit:", (temp * 9/5) + 32)
        elif choice == "2":
            print("Celsius:", (temp - 32) * 5/9)
        elif choice == "3":
            print("Kelvin:", temp + 273.15)
        else:
            print("Invalid choice!")

    except ValueError:
        print("Invalid temperature!")


def distance_converter():
    print("\n--- DISTANCE CONVERTER ---")
    print("1. Kilometer to Meter")
    print("2. Meter to Kilometer")
    print("3. Meter to Centimeter")
    print("4. Kilometer to Mile")

    try:
        choice = input("Choose conversion: ")
        distance = float(input("Enter distance: "))

        if distance < 0:
            print("Distance cannot be negative!")
            return

        if choice == "1":
            print("Meters:", distance * 1000)
        elif choice == "2":
            print("Kilometers:", distance / 1000)
        elif choice == "3":
            print("Centimeters:", distance * 100)
        elif choice == "4":
            print("Miles:", distance * 0.621371)
        else:
            print("Invalid choice!")

    except ValueError:
        print("Invalid distance!")


def weight_converter():
    print("\n--- WEIGHT CONVERTER ---")
    print("1. Kilogram to Gram")
    print("2. Gram to Kilogram")
    print("3. Kilogram to Pound")

    try:
        choice = input("Choose conversion: ")
        weight = float(input("Enter weight: "))

        if weight < 0:
            print("Weight cannot be negative!")
            return

        if choice == "1":
            print("Grams:", weight * 1000)
        elif choice == "2":
            print("Kilograms:", weight / 1000)
        elif choice == "3":
            print("Pounds:", weight * 2.20462)
        else:
            print("Invalid choice!")

    except ValueError:
        print("Invalid weight!")


def main():
    while True:
        print("\n===== TXON PYTHON UTILITY TOOL =====")
        print("1. Calculator")
        print("2. Temperature Converter")
        print("3. Distance Converter")
        print("4. Weight Converter")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator()
        elif choice == "2":
            temperature_converter()
        elif choice == "3":
            distance_converter()
        elif choice == "4":
            weight_converter()
        elif choice == "5":
            print("Thank you for using TXON Utility Tool!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
