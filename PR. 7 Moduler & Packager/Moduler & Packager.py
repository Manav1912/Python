from toolkit import datetime_module, math_module, random_module, uuid_module, file_module
import importlib


def datetime_menu():
    while True:
        print("\n--- Date and Time Operations ---")
        print("1. Show current date and time")
        print("2. Find days between two dates")
        print("3. Show date in custom format")
        print("4. Stopwatch")
        print("5. Countdown")
        print("6. Main Menu")
        choice = input("Choose: ").strip()

        if choice == "1":
            print("Current:", datetime_module.current_datetime())
        elif choice == "2":
            try:
                d1 = input("First date (YYYY-MM-DD): ")
                d2 = input("Second date (YYYY-MM-DD): ")
                print("Days between dates:", datetime_module.date_difference(d1, d2))
            except ValueError as error:
                print("Invalid date:", error)
        elif choice == "3":
            print(datetime_module.custom_date_format())
        elif choice == "4":
            datetime_module.stopwatch()
        elif choice == "5":
            try:
                datetime_module.countdown(int(input("Seconds: ")))
            except ValueError as error:
                print("Enter a valid non-negative whole number.", error)
        elif choice == "6":
            return
        else:
            print("Please choose from 1 to 6.")


def math_menu():
    while True:
        print("\n--- Mathematical Operations ---")
        print("1. Factorial")
        print("2. Compound Interest")
        print("3. Trigonometry")
        print("4. Area of Shapes")
        print("5. Logarithm")
        print("6. Main Menu")
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                print("Factorial:", math_module.factorial(int(input("Enter number: "))))
            elif choice == "2":
                p = float(input("Principal amount: "))
                r = float(input("Annual rate (%): "))
                t = int(input("Number of years: "))
                amount, interest = math_module.compound_interest(p, r, t)
                print("Final Amount:", round(amount, 2))
                print("Compound Interest:", round(interest, 2))
            elif choice == "3":
                angle = float(input("Angle in degrees: "))
                for operation in ("sin", "cos", "tan"):
                    print(operation, "=", round(math_module.trigonometry(angle, operation), 4))
            elif choice == "4":
                print("1.Circle  2.Rectangle  3.Triangle")
                shape = input("Choose shape: ").strip()
                if shape == "1":
                    result = math_module.circle_area(float(input("Radius: ")))
                elif shape == "2":
                    result = math_module.rectangle_area(
                        float(input("Length: ")), float(input("Width: ")))
                elif shape == "3":
                    result = math_module.triangle_area(
                        float(input("Base: ")), float(input("Height: ")))
                else:
                    print("Unknown shape.")
                    continue
                print("Area:", round(result, 2))
            elif choice == "5":
                print("Natural logarithm:", round(math_module.logarithm(float(input("Positive number: "))), 4))
            elif choice == "6":
                return
            else:
                print("Please choose from 1 to 6.")
        except (ValueError, ZeroDivisionError) as error:
            print("Error:", error)


def random_menu():
    while True:
        print("\n--- Random Data Generation ---")
        print("1. Random Number")
        print("2. Random List")
        print("3. Password Generator")
        print("4. OTP Generator")
        print("5. Guessing Game")
        print("6. Main Menu")
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                low = int(input("Minimum: "))
                high = int(input("Maximum: "))
                print("Random number:", random_module.make_number(low, high))
            elif choice == "2":
                size = int(input("List size: "))
                low = int(input("Minimum value: "))
                high = int(input("Maximum value: "))
                print("Random list:", random_module.make_list(size, low, high))
            elif choice == "3":
                length = int(input("Password length (minimum 4): "))
                print("Password:", random_module.make_password(length))
            elif choice == "4":
                print("Your OTP:", random_module.make_otp())
            elif choice == "5":
                random_module.play_guessing_game()
            elif choice == "6":
                return
            else:
                print("Please choose from 1 to 6.")
        except ValueError as error:
            print("Error:", error)


def explore_module():
    name = input("Module name (math, random, time, datetime, uuid): ").strip()
    try:
        selected = importlib.import_module(name)
        print("Public attributes:")
        print([item for item in dir(selected) if not item.startswith("_")])
    except ImportError:
        print("Module could not be found.")


def main():
    while True:
        print("\n" + "=" * 34)
        print("       MULTI-UTILITY TOOLKIT")
        print("=" * 34)
        print("1. Date and Time")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate UUID")
        print("5. File Operations")
        print("6. Explore Module Attributes")
        print("7. Exit")
        choice = input("Enter option: ").strip()

        if choice == "1":
            datetime_menu()
        elif choice == "2":
            math_menu()
        elif choice == "3":
            random_menu()
        elif choice == "4":
            print("New UUID:", uuid_module.create_identifier())
        elif choice == "5":
            file_module.show_file_menu()
        elif choice == "6":
            explore_module()
        elif choice == "7":
            print("Thank you for using Multi-Utility Toolkit!")
            break
        else:
            print("Invalid option. Enter 1 to 7.")


if __name__ == "__main__":
    main()
