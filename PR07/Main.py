# Multi-Utility Toolkit Program

import datetime
import time
import math
import random
import string
import uuid
import secrets
import PR07.file_operations as file_operations


# 1. Date and Time Operations
def datetime_operations():

    while True:

        print("\nDatetime and Time Operations:")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            now = datetime.datetime.now()

            print("Current Date and Time:",
                  now.strftime("%Y-%m-%d %H:%M:%S"))

        elif choice == "2":

            d1 = input("Enter first date (YYYY-MM-DD): ")
            d2 = input("Enter second date (YYYY-MM-DD): ")

            date1 = datetime.datetime.strptime(d1, "%Y-%m-%d")
            date2 = datetime.datetime.strptime(d2, "%Y-%m-%d")

            difference = abs((date2 - date1).days)

            print("Difference:", difference, "days")

        elif choice == "3":

            date = input("Enter date (YYYY-MM-DD): ")

            d = datetime.datetime.strptime(date, "%Y-%m-%d")

            print("Formatted Date:", d.strftime("%d/%m/%Y"))
            print("Day:", d.strftime("%A"))
            print("Month:", d.strftime("%B"))

        elif choice == "4":

            input("Press Enter to start stopwatch...")

            start = time.perf_counter()

            input("Press Enter to stop stopwatch...")

            end = time.perf_counter()

            print("Elapsed Time:", round(end - start, 2),
                  "seconds")

        elif choice == "5":

            seconds = int(input("Enter countdown seconds: "))

            if seconds < 0:
                print("Enter a positive number.")
                continue

            while seconds > 0:

                print(seconds)
                time.sleep(1)
                seconds -= 1

            print("Time's Up!")

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# 2. Mathematical Operations
def mathematical_operations():

    while True:

        print("\nMathematical Operations:")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            n = int(input("Enter a number: "))

            if n < 0:
                print("Factorial is not defined for negative numbers.")
            else:
                print("Factorial:", math.factorial(n))

        elif choice == "2":

            p = float(input("Enter principal amount: "))
            r = float(input("Enter rate of interest (in %): "))
            t = float(input("Enter time (in years): "))

            amount = p * (1 + r / 100) ** t
            interest = amount - p

            print("Compound Amount:", round(amount, 2))
            print("Compound Interest:", round(interest, 2))

        elif choice == "3":

            angle = float(input("Enter angle in degrees: "))

            radian = math.radians(angle)

            print("Sin:", round(math.sin(radian), 4))
            print("Cos:", round(math.cos(radian), 4))

            if abs(math.cos(radian)) < 0.000000001:
                print("Tan: Undefined")
            else:
                print("Tan:", round(math.tan(radian), 4))

        elif choice == "4":

            print("\n1. Circle")
            print("2. Rectangle")
            print("3. Triangle")
            print("4. Square")

            shape = input("Select shape: ")

            if shape == "1":

                radius = float(input("Enter radius: "))
                area = math.pi * radius ** 2

                print("Area of Circle:", round(area, 2))

            elif shape == "2":

                length = float(input("Enter length: "))
                width = float(input("Enter width: "))

                print("Area of Rectangle:", length * width)

            elif shape == "3":

                base = float(input("Enter base: "))
                height = float(input("Enter height: "))

                print("Area of Triangle:", 0.5 * base * height)

            elif shape == "4":

                side = float(input("Enter side: "))

                print("Area of Square:", side ** 2)

            else:
                print("Invalid shape!")

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


# 3. Random Data Generation
def random_operations():

    while True:

        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            start = int(input("Enter starting number: "))
            end = int(input("Enter ending number: "))

            print("Random Number:", random.randint(start, end))

        elif choice == "2":

            n = int(input("Enter list size: "))

            numbers = []

            for i in range(n):
                numbers.append(random.randint(1, 100))

            print("Random List:", numbers)

        elif choice == "3":

            length = int(input("Enter password length: "))

            if length <= 0:
                print("Enter a valid password length.")
                continue

            characters = (string.ascii_letters +
                          string.digits +
                          string.punctuation)

            password = ""

            for i in range(length):
                password += secrets.choice(characters)

            print("Generated Password:", password)

        elif choice == "4":

            otp = secrets.randbelow(900000) + 100000

            print("Generated OTP:", otp)

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


# 4. Generate Unique Identifier
def generate_uuid():

    print("\nGenerate Unique Identifiers:")

    unique_id = uuid.uuid4()

    print("Generated UUID:", unique_id)


# 5. File Operations using Custom Module
def file_menu():

    while True:

        print("\nFile Operations:")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "5":
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice!")
            continue

        filename = input("Enter file name: ")

        if not filename.endswith(".txt"):
            print("Please enter a .txt file name.")
            continue

        try:

            if choice == "1":

                file_operations.create_file(filename)

            elif choice == "2":

                data = input("Enter data to write: ")

                file_operations.write_file(filename, data)

            elif choice == "3":

                file_operations.read_file(filename)

            elif choice == "4":

                data = input("Enter data to append: ")

                file_operations.append_file(filename, data)

        except FileNotFoundError:

            print("Error: File does not exist!")

        except FileExistsError:

            print("Error: File already exists!")

        except OSError:

            print("Error: Unable to access the file!")


# 6. Explore Module Attributes using dir()
def explore_module():

    print("\nExplore Module Attributes:")

    name = input("Enter module name to explore: ")

    modules = {
        "math": math,
        "datetime": datetime,
        "time": time,
        "random": random,
        "string": string,
        "uuid": uuid,
        "secrets": secrets,
        "file_operations": file_operations
    }

    if name in modules:

        print("Available Attributes in", name, "module:")

        print(dir(modules[name]))

    else:
        print("Invalid module name!")


# Main Program
print("================================")
print("Welcome to Multi-Utility Toolkit")
print("================================")

while True:

    print("\nChoose an option:")
    print("1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers (UUID)")
    print("5. File Operations (Custom Module)")
    print("6. Explore Module Attributes (dir())")
    print("7. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":
            datetime_operations()

        elif choice == "2":
            mathematical_operations()

        elif choice == "3":
            random_operations()

        elif choice == "4":
            generate_uuid()

        elif choice == "5":
            file_menu()

        elif choice == "6":
            explore_module()

        elif choice == "7":

            print("================================")
            print("Thank you for using the Multi-Utility Toolkit!")
            print("================================")
            break

        else:
            print("Invalid choice! Please select 1 to 7.")

    except ValueError:

        print("Invalid input! Please enter valid data.")