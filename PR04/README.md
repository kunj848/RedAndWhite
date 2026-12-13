
# Data Analyzer and Transformer

## 1. Project Introduction

The Data Analyzer and Transformer is a menu-driven Python 
application designed to perform various data analysis and 
transformation operations on a one-dimensional list.

This project demonstrates fundamental Python programming 
concepts such as built-in functions, user-defined functions, 
recursion, lambda functions, sorting, multiple return values 
and exception handling.

## 2. Project Objectives

- Understand fundamental Python programming concepts.
- Accept and store data dynamically from the user.
- Perform mathematical and statistical operations.
- Understand built-in and user-defined functions.
- Implement factorial calculation using recursion.
- Filter data using lambda functions.
- Sort data in ascending and descending order.
- Return multiple values from a function.
- Implement menu-driven programming.
- Handle invalid inputs using exception handling.

## 3. Features

| Option | Feature | Description |
|--------|---------|-------------|
| 1 | Input Data | Accept integer values from the user. |
| 2 | Data Summary | Display count, minimum, maximum, sum and average. |
| 3 | Factorial | Calculate factorial using recursion. |
| 4 | Filter Data | Filter values using a lambda function. |
| 5 | Sort Data | Sort values in ascending or descending order. |
| 6 | Dataset Statistics | Return multiple statistical values. |
| 7 | Exit Program | Terminate the application. |

## 4. Technologies Used

- Programming Language: Python 3
- Development Environment: Jupyter Notebook
- Operating System: Windows / Linux / macOS
- Interface: Command Line Interface (CLI)
- External Libraries: Not Required

## 5. Python Concepts Covered

| Concept | Implementation |
|---------|----------------|
| Variables | Store data and user input. |
| List | Store one-dimensional integer data. |
| Global Variable | Access and update the global dataset. |
| Built-in Functions | len(), min(), max(), sum(), round() |
| User-defined Functions | Create separate functions for operations. |
| Recursion | Calculate factorial. |
| Lambda Function | Filter data using a threshold value. |
| Sorting | Use sorted() for ascending and descending order. |
| Multiple Return Values | Return minimum, maximum, sum and average. |
| Conditional Statements | if, elif and else |
| Looping Statements | while loop |
| Exception Handling | try, except, ValueError and RecursionError |

## 6. Project Folder Structure

Data-Analyzer-and-Transformer/
│
├── data_analyzer.py
├── Data_Analyzer.ipynb
└── README.md

The Python script and notebook filenames are suggested.
The notebook version is optional.

## 7. Installation and Execution

### Step 1: Check Python Installation

```cmd
python --version
```

### Step 2: Install Jupyter Notebook

```cmd
pip install notebook
```

### Step 3: Start Jupyter Notebook

```cmd
jupyter notebook
```

Alternatively:

```cmd
python -m notebook
```

### Step 4: Execute the Program

1. Open Jupyter Notebook in the browser.
2. Create a new Python 3 notebook.
3. Copy and paste the complete Python program.
4. Press Shift + Enter.
5. Select an operation from the main menu.
6. Select option 7 to exit the program.

### Run Using Command Prompt

```cmd
python data_analyzer.py
```

## 8. Program Functions

| Function | Description |
|----------|-------------|
| input_data() | Accept and store integer data. |
| summary() | Display dataset summary. |
| factorial(n) | Calculate factorial using recursion. |
| filter_data() | Filter data using a lambda function. |
| sort_data() | Sort data in ascending or descending order. |
| statistics() | Return multiple statistical values. |

## 9. Sample Output

### Main Menu

```text
Welcome to the Data Analyzer and Transformer Program

Main Menu:
1. Input Data
2. Display Data Summary (Built-in Functions)
3. Calculate Factorial (Recursion)
4. Filter Data by Threshold (Lambda Function)
5. Sort Data
6. Display Dataset Statistics (Return Multiple Values)
7. Exit Program

Please enter your choice:
```

### Operation 1: Input Data

```text
Please enter your choice: 1

Enter data for a 1D array (separated by spaces):
50 10 30 20 40

Data has been stored successfully!
```

### Operation 2: Display Data Summary

```text
Please enter your choice: 2

Data Summary:
Total elements: 5
Minimum value: 10
Maximum value: 50
Sum of all values: 150
Average value: 30.0
```

### Operation 3: Calculate Factorial

```text
Please enter your choice: 3

Enter a number to calculate its factorial: 5

Factorial of 5 is: 120
```

### Operation 4: Filter Data

```text
Please enter your choice: 4

Enter a threshold value: 30

Filtered Data (values >= 30 ):
50, 30, 40
```

### Operation 5: Sort Data

#### Ascending Order

```text
Please enter your choice: 5

Choose sorting option:
1. Ascending
2. Descending

Enter your choice: 1

Sorted Data in Ascending Order:
10, 20, 30, 40, 50
```

#### Descending Order

```text
Please enter your choice: 5

Choose sorting option:
1. Ascending
2. Descending

Enter your choice: 2

Sorted Data in Descending Order:
50, 40, 30, 20, 10
```

### Operation 6: Dataset Statistics

```text
Please enter your choice: 6

Dataset Statistics:
Minimum value: 10
Maximum value: 50
Sum of all values: 150
Average value: 30.0
```

### Operation 7: Exit Program

```text
Please enter your choice: 7

Thank you for using the Data Analyzer
and Transformer Program. Goodbye!
```

## 10. Program Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Initialize Empty List]
    B --> C[Display Main Menu]
    C --> D[Enter Choice]
    D --> E{Select Operation}

    E -->|1| F[Input Data]
    E -->|2| G[Display Summary]
    E -->|3| H[Calculate Factorial]
    E -->|4| I[Filter Data]
    E -->|5| J[Sort Data]
    E -->|6| K[Display Statistics]
    E -->|7| L([Exit Program])
    E -->|Invalid| M[Display Error]

    F --> C
    G --> C
    H --> C
    I --> C
    J --> C
    K --> C
    M --> C
```

## 11. Exception Handling

The program handles the following errors:

| Exception | Description |
|-----------|-------------|
| ValueError | Handles invalid integer input. |
| RecursionError | Handles excessive recursive calls. |
| Empty Dataset | Prevents operations without input data. |
| Negative Number | Prevents negative factorial calculations. |
| Invalid Choice | Displays an appropriate error message. |

## 12. Advantages

- Easy to understand and execute.
- User-friendly menu-driven interface.
- Dynamic user input.
- Modular programming structure.
- Reusable functions.
- Built-in exception handling.
- No external dependencies.
- Suitable for Python beginners.

## 13. Limitations

- Supports integer input only.
- Uses a standard Python list, not a NumPy array.
- Data is stored temporarily in memory.
- Data is lost when the program exits.
- Large factorial calculations may exceed the recursion limit.
- Filtering and sorting do not modify the original dataset.

## 14. Future Enhancements

- Integrate NumPy for numerical operations.
- Integrate Pandas for advanced data analysis.
- Add data visualization using Matplotlib.
- Add CSV and Excel import/export functionality.
- Calculate median, mode and standard deviation.
- Develop a graphical user interface using Tkinter.
- Implement permanent data storage.
- Support floating-point values.

## 15. Learning Outcomes

After completing this project, students will understand:

- Python functions and built-in functions.
- List operations and data manipulation.
- Recursive programming.
- Lambda expressions and filtering.
- Sorting techniques.
- Multiple return values.
- Menu-driven application development.
- Exception handling.

## 16. Conclusion

The Data Analyzer and Transformer project demonstrates 
the practical implementation of fundamental Python 
programming concepts.

It provides a simple and interactive environment for 
performing data analysis, mathematical calculations, 
filtering, sorting and statistical operations.

This project is suitable for academic practical 
examinations, laboratory assignments and beginner-level 
Python programming practice.
