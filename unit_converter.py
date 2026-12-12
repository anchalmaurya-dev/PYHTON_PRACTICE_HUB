def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles * 1.60934


def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


def kg_to_grams(kg):
    return kg * 1000


def unit_converter():
    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Grams")

    choice = input("Enter your choice: ")

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice!")
        return

    value = float(input("Enter value: "))

    if choice == "1":
        result = km_to_miles(value)

    elif choice == "2":
        result = miles_to_km(value)

    elif choice == "3":
        result = celsius_to_fahrenheit(value)

    elif choice == "4":
        result = fahrenheit_to_celsius(value)

    else:
        result = kg_to_grams(value)

    print("Converted value:", result)


if __name__ == "__main__":
    unit_converter()