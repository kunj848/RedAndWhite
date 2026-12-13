# Data Analyzer and Transformer Program

data = []


# 1. Input Data
def input_data():
    """Accept data from the user and store it in a list."""

    global data

    data = list(map(int, input(
        "Enter data for a 1D array (separated by spaces): "
    ).split()))

    print("Data has been stored successfully!")


# 2. Display Data Summary
def summary():
    """Display data summary using built-in functions."""

    print("\nData Summary:")
    print("Total elements:", len(data))
    print("Minimum value:", min(data))
    print("Maximum value:", max(data))
    print("Sum of all values:", sum(data))
    print("Average value:", round(sum(data) / len(data), 2))


# 3. Calculate Factorial using Recursion
def factorial(n):
    """Calculate factorial using recursion."""

    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# 4. Filter Data using Lambda Function
def filter_data():
    """Filter data using a lambda function."""

    threshold = int(input(
        "Enter a threshold value: "
    ))

    result = list(filter(lambda x: x >= threshold, data))

    print("\nFiltered Data (values >=", threshold, "):")
    print(*result, sep=", ")


# 5. Sort Data
def sort_data():
    """Sort data in ascending or descending order."""

    print("\nChoose sorting option:")
    print("1. Ascending")
    print("2. Descending")

    choice = input("Enter your choice: ")

    if choice == "1":

        result = sorted(data)

        print("\nSorted Data in Ascending Order:")
        print(*result, sep=", ")

    elif choice == "2":

        result = sorted(data, reverse=True)

        print("\nSorted Data in Descending Order:")
        print(*result, sep=", ")

    else:
        print("Invalid sorting option!")


# 6. Return Multiple Values
def statistics():
    """Return minimum, maximum, sum and average values."""

    minimum = min(data)
    maximum = max(data)
    total = sum(data)
    average = round(total / len(data), 2)

    return minimum, maximum, total, average


# Main Program
print("Welcome to the Data Analyzer and Transformer Program")

while True:

    print("\nMain Menu:")
    print("1. Input Data")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple Values)")
    print("7. Exit Program")

    choice = input("Please enter your choice: ")

    try:

        if choice == "1":
            input_data()

        elif choice in ("2", "4", "5", "6") and not data:
            print("Please input data first!")

        elif choice == "2":
            summary()

        elif choice == "3":

            n = int(input(
                "Enter a number to calculate its factorial: "
            ))

            if n < 0:
                print("Please enter a non-negative number.")
            else:
                print("Factorial of", n, "is:", factorial(n))

        elif choice == "4":
            filter_data()

        elif choice == "5":
            sort_data()

        elif choice == "6":

            minimum, maximum, total, average = statistics()

            print("\nDataset Statistics:")
            print("Minimum value:", minimum)
            print("Maximum value:", maximum)
            print("Sum of all values:", total)
            print("Average value:", average)

        elif choice == "7":

            print("Thank you for using the Data Analyzer")
            print("and Transformer Program. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1 to 7.")

    except ValueError:
        print("Invalid input! Please enter integer values.")

    except RecursionError:
        print("Number is too large for recursive factorial.")