def factorial(n):
    """Calculate factorial using recursion."""
    if n < 0:
        return None
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def get_dataset_statistics(data):
    """Return multiple values: min, max, sum, and average."""
    if not data:
        return None, None, None, None
    min_val = min(data)
    max_val = max(data)
    total_sum = sum(data)
    avg_val = total_sum / len(data)
    return min_val, max_val, total_sum, avg_val


def main():
    data = []
    
    print("Welcome to the Data Analyzer and Transformer Program\n")
    
    while True:
        print("Main Menu:")
        print("1. Input Data")
        print("2. Display Data Summary (Built-in Functions)")
        print("3. Calculate Factorial (Recursion)")
        print("4. Filter Data by Threshold (Lambda Function)")
        print("5. Sort Data")
        print("6. Display Dataset Statistics (Return Multiple Values)")
        print("7. Exit Program")
        
        choice = input("Please enter your choice: ").strip()
        print()
        
        if choice == '1':
            user_input = input("Enter data for a 1D array (separated by spaces):\n").strip()
            if user_input:
                try:
                    data = [int(x) if x.lstrip('-').isdigit() else float(x) for x in user_input.split()]
                    print("\nData has been stored successfully!\n")
                except ValueError:
                    print("\nInvalid input! Please enter valid numeric values separated by spaces.\n")
            else:
                print("\nNo data entered.\n")
                
        elif choice == '2':
            if not data:
                print("No data available! Please input data first (Option 1).\n")
            else:
                total_elements = len(data)
                min_val = min(data)
                max_val = max(data)
                sum_val = sum(data)
                avg_val = sum_val / total_elements
                
                print("Data Summary:")
                print(f"- Total elements: {total_elements}")
                print(f"- Minimum value: {min_val}")
                print(f"- Maximum value: {max_val}")
                print(f"- Sum of all values: {sum_val}")
                print(f"- Average value: {avg_val:.2f}\n")
                
        elif choice == '3':
            num_input = input("Enter a number to calculate its factorial: ").strip()
            try:
                num = int(num_input)
                if num < 0:
                    print("Factorial is not defined for negative numbers.\n")
                else:
                    fact_val = factorial(num)
                    print(f"\nFactorial of {num} is: {fact_val}\n")
            except ValueError:
                print("Please enter a valid integer.\n")
                
        elif choice == '4':
            if not data:
                print("No data available! Please input data first (Option 1).\n")
            else:
                thresh_input = input("Enter a threshold value to filter out data above this value:\n").strip()
                try:
                    threshold = float(thresh_input)
                    # Filter using a lambda function: values >= threshold
                    filtered_data = list(filter(lambda x: x >= threshold, data))
                    print(f"\nFiltered Data (values >= {int(threshold) if threshold.is_integer() else threshold}):")
                    print(", ".join(map(str, filtered_data)) + "\n")
                except ValueError:
                    print("Please enter a valid numeric threshold.\n")
                    
        elif choice == '5':
            if not data:
                print("No data available! Please input data first (Option 1).\n")
            else:
                print("Choose sorting option:")
                print("1. Ascending")
                print("2. Descending\n")
                sort_choice = input("Enter your choice: ").strip()
                print()
                
                if sort_choice == '1':
                    sorted_data = sorted(data)
                    print("Sorted Data in Ascending Order:")
                    print(", ".join(map(str, sorted_data)) + "\n")
                elif sort_choice == '2':
                    sorted_data = sorted(data, reverse=True)
                    print("Sorted Data in Descending Order:")
                    print(", ".join(map(str, sorted_data)) + "\n")
                else:
                    print("Invalid sorting option chosen.\n")
                    
        elif choice == '6':
            if not data:
                print("No data available! Please input data first (Option 1).\n")
            else:
                min_val, max_val, total_sum, avg_val = get_dataset_statistics(data)
                print("Dataset Statistics:")
                print(f"- Minimum value: {min_val}")
                print(f"- Maximum value: {max_val}")
                print(f"- Sum of all values: {total_sum}")
                print(f"- Average value: {avg_val:.2f}\n")
                
        elif choice == '7':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please choose an option between 1 and 7.\n")


if __name__ == "__main__":
    main()

