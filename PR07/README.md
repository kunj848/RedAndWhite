
# Multi-Utility Toolkit Using Python

## 1. Project Introduction

The Multi-Utility Toolkit is a menu-driven Python application
that provides multiple utility operations within a single
program.

The application allows users to perform date and time
operations, mathematical calculations, random data generation,
password generation, OTP generation, UUID generation and
file handling operations.

It also provides functionality to explore Python module
attributes using the built-in dir() function.

This project demonstrates the practical implementation of
Python standard library modules, user-defined modules,
functions, file handling and exception handling.

## 2. Project Objectives

- Understand Python built-in and standard library modules.
- Create and import custom Python modules.
- Perform date and time operations.
- Implement mathematical calculations.
- Generate random numbers and lists.
- Generate random passwords and OTPs using secrets.
- Generate unique identifiers using UUID.
- Perform file creation, reading, writing and appending.
- Explore module attributes using dir().
- Implement exception handling.
- Develop a menu-driven Python application.
- Understand modular programming.

## 3. Project Features

| Option | Feature | Description |
|--------|---------|-------------|
| 1 | Date and Time | Perform date and time operations. |
| 2 | Mathematics | Perform mathematical calculations. |
| 3 | Random Data | Generate numbers, lists, passwords and OTPs. |
| 4 | UUID | Generate random unique identifiers. |
| 5 | File Operations | Create, write, read and append files. |
| 6 | Module Explorer | Display module attributes using dir(). |
| 7 | Exit | Terminate the application. |

## 4. Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Programming language |
| Jupyter Notebook | Development environment |
| Command Prompt | Program execution |
| Standard Library | Utility operations |
| Custom Module | File handling operations |
| Text Files | File-based data storage |
| CLI | Menu-driven user interface |

No third-party Python libraries are required to run
the Python script.

## 5. Project Folder Structure

```text
Multi-Utility-Toolkit/
│
├── main.py
├── Multi_Utility_Toolkit.ipynb
├── README.md
│
└── PR07/
    ├── __init__.py
    └── file_operations.py
```

### File Description

| File | Description |
|------|-------------|
| main.py | Main menu-driven Python application. |
| Multi_Utility_Toolkit.ipynb | Optional Jupyter Notebook version. |
| file_operations.py | Custom file handling module. |
| __init__.py | Initializes PR07 as a Python package. |
| README.md | Complete project documentation. |

The main.py and notebook filenames are suggested names.

Text files are created dynamically during execution.

## 6. Python Modules Used

| Module | Purpose |
|--------|---------|
| datetime | Date and time operations |
| time | Stopwatch and countdown timer |
| math | Mathematical calculations |
| random | Random number and list generation |
| string | Letters, digits and special characters |
| uuid | Unique identifier generation |
| secrets | Security-oriented random generation |
| file_operations | Custom file handling operations |

### Import Statements

```python
import datetime
import time
import math
import random
import string
import uuid
import secrets
import PR07.file_operations as file_operations
```

## 7. Date and Time Operations

This module provides functionality for working with
dates, time, stopwatch and countdown timers.

### Available Operations

1. Display current date and time.
2. Calculate difference between two dates.
3. Format date.
4. Stopwatch.
5. Countdown timer.
6. Back to Main Menu.

### Methods Used

| Method | Description |
|--------|-------------|
| datetime.datetime.now() | Returns current date and time. |
| strftime() | Converts date into a formatted string. |
| strptime() | Converts a string into a datetime object. |
| time.perf_counter() | Measures elapsed time. |
| time.sleep() | Pauses execution for specified seconds. |
| abs() | Returns the absolute date difference. |

### Sample Output

```text
Enter your choice: 1

Current Date and Time: 2026-12-13 16:45:00
```

### Calculate Date Difference

```text
Enter first date (YYYY-MM-DD): 2026-12-01
Enter second date (YYYY-MM-DD): 2026-12-13

Difference: 12 days
```

### Date Formatting

```text
Enter date (YYYY-MM-DD): 2026-12-13

Formatted Date: 13/12/2026
Day: Sunday
Month: December
```

### Stopwatch

```text
Press Enter to start stopwatch...
Press Enter to stop stopwatch...

Elapsed Time: 5.24 seconds
```

### Countdown Timer

```text
Enter countdown seconds: 5

5
4
3
2
1
Time's Up!
```

## 8. Mathematical Operations

This module performs mathematical calculations using
Python's math module and arithmetic operators.

### Available Operations

1. Calculate Factorial.
2. Solve Compound Interest.
3. Trigonometric Calculations.
4. Area of Geometric Shapes.
5. Back to Main Menu.

### Methods Used

| Method | Description |
|--------|-------------|
| math.factorial() | Calculates factorial. |
| math.radians() | Converts degrees into radians. |
| math.sin() | Calculates sine. |
| math.cos() | Calculates cosine. |
| math.tan() | Calculates tangent. |
| math.pi | Provides the value of pi. |
| round() | Rounds numerical values. |

### Factorial Calculation

```text
Enter a number: 5

Factorial: 120
```

### Compound Interest

Formula:

A = P * (1 + R / 100) ** T

CI = A - P

Where:

- P = Principal amount
- R = Annual interest rate
- T = Time in years
- A = Compound amount
- CI = Compound interest

The program uses annual compounding.

```text
Enter principal amount: 10000
Enter rate of interest (in %): 10
Enter time (in years): 2

Compound Amount: 12100.0
Compound Interest: 2100.0
```

### Trigonometric Calculations

```text
Enter angle in degrees: 30

Sin: 0.5
Cos: 0.866
Tan: 0.5774
```

### Area of Geometric Shapes

| Shape | Formula |
|-------|---------|
| Circle | pi * radius ** 2 |
| Rectangle | length * width |
| Triangle | 0.5 * base * height |
| Square | side ** 2 |

Example:

```text
1. Circle
2. Rectangle
3. Triangle
4. Square

Select shape: 1
Enter radius: 5

Area of Circle: 78.54
```

## 9. Random Data Generation

This module generates random numbers, lists,
passwords and OTPs.

### Available Operations

1. Generate Random Number.
2. Generate Random List.
3. Create Random Password.
4. Generate Random OTP.
5. Back to Main Menu.

### Methods and Constants Used

| Method / Constant | Description |
|-------------------|-------------|
| random.randint() | Generates a random integer. |
| secrets.choice() | Selects a cryptographically strong random item. |
| secrets.randbelow() | Generates a secure random integer below a limit. |
| string.ascii_letters | Contains uppercase and lowercase letters. |
| string.digits | Contains digits from 0 to 9. |
| string.punctuation | Contains punctuation characters. |
| append() | Adds an element to a list. |

### Random Number

```text
Enter starting number: 1
Enter ending number: 100

Random Number: 47
```

### Random List

```text
Enter list size: 5

Random List: [12, 45, 78, 23, 91]
```

### Random Password

```text
Enter password length: 12

Generated Password: A7@kP9#xL2$m
```

### Random OTP

```text
Generated OTP: 583921
```

The OTP is a randomly generated six-digit number.

The secrets module is used instead of random for
password and OTP generation.

The program generates OTPs but does not implement
OTP delivery, verification or expiration.

## 10. UUID Generation

UUID stands for Universally Unique Identifier.

The uuid module generates identifiers that can be
used for identifying records, users or transactions.

### Method Used

```python
uuid.uuid4()
```

### Sample Output

```text
Generate Unique Identifiers:

Generated UUID: 550e8400-e29b-41d4-a716-446655440000
```

UUID version 4 uses random values to generate
identifiers with a very low probability of collision.

## 11. Custom Module: file_operations.py

A custom module is a Python file containing reusable
functions that can be imported into another program.

The file_operations.py module provides four basic
file handling operations.

### Complete Custom Module

```python
# Custom Module: file_operations.py

# Create a new file
def create_file(filename):

    with open(filename, "x") as file:
        pass

    print("File created successfully!")


# Write data into a file
def write_file(filename, data):

    with open(filename, "w") as file:
        file.write(data)

    print("Data written successfully!")


# Read data from a file
def read_file(filename):

    with open(filename, "r") as file:
        print("File Content:")
        print(file.read())


# Append data into a file
def append_file(filename, data):

    with open(filename, "a") as file:
        file.write("\n" + data)

    print("Data appended successfully!")
```

### Custom Module Functions

| Function | Description |
|----------|-------------|
| create_file(filename) | Creates a new empty file. |
| write_file(filename, data) | Writes data into a file. |
| read_file(filename) | Reads and displays file content. |
| append_file(filename, data) | Adds data at the end of a file. |

### File Handling Modes

| Mode | Name | Description |
|------|------|-------------|
| x | Exclusive Creation | Creates a new file; fails if it exists. |
| w | Write | Creates a file or overwrites existing content. |
| r | Read | Reads an existing file. |
| a | Append | Adds data at the end or creates a file. |

The with statement automatically closes the file
after completing the operation.

### Import Custom Module

```python
import PR07.file_operations as file_operations
```

### Calling Custom Module Functions

```python
file_operations.create_file("demo.txt")

file_operations.write_file(
    "demo.txt", "Welcome to Python"
)

file_operations.read_file("demo.txt")

file_operations.append_file(
    "demo.txt", "Learning File Handling"
)
```

## 12. File Operations Sample Output

### File Operations Menu

```text
File Operations:

1. Create a new file
2. Write to a file
3. Read from a file
4. Append to a file
5. Back to Main Menu
```

### Create a File

```text
Enter your choice: 1
Enter file name: demo.txt

File created successfully!
```

### Write Data

```text
Enter your choice: 2
Enter file name: demo.txt
Enter data to write: Welcome to Python

Data written successfully!
```

### Read Data

```text
Enter your choice: 3
Enter file name: demo.txt

File Content:
Welcome to Python
```

### Append Data

```text
Enter your choice: 4
Enter file name: demo.txt
Enter data to append: Learning File Handling

Data appended successfully!
```

### Final File Content

```text
Welcome to Python
Learning File Handling
```

## 13. Explore Module Attributes Using dir()

The dir() function returns a list of attribute names
available in a specified Python object or module.

### Syntax

```python
dir(module_name)
```

### Example

```python
import math

print(dir(math))
```

### Supported Modules

- math
- datetime
- time
- random
- string
- uuid
- secrets
- file_operations

### Sample Output

```text
Enter module name to explore: math

Available Attributes in math module:

['acos', 'asin', 'atan', 'ceil', 'cos',
 'factorial', 'floor', 'pi', 'sin',
 'sqrt', 'tan', ...]
```

The displayed attribute list is abbreviated.
Actual attributes depend on the Python version.

## 14. Main Program Functions

| Function | Description |
|----------|-------------|
| datetime_operations() | Manages date and time operations. |
| mathematical_operations() | Performs mathematical calculations. |
| random_operations() | Generates random data. |
| generate_uuid() | Generates a UUID version 4. |
| file_menu() | Manages custom file operations. |
| explore_module() | Displays module attributes. |

## 15. Python Concepts Covered

| Concept | Implementation |
|---------|----------------|
| Variables | Store values and user input. |
| Data Types | Integer, float, string, list and dictionary. |
| Operators | Arithmetic, comparison and logical operations. |
| Functions | Separate utility operations. |
| Modules | Import standard library modules. |
| Custom Modules | Create file_operations.py. |
| Packages | Organize modules inside PR07. |
| Conditional Statements | if, elif and else. |
| Loops | while and for loops. |
| Lists | Store generated random numbers. |
| Dictionary | Map module names to module objects. |
| File Handling | Create, read, write and append. |
| Exception Handling | Handle invalid input and file errors. |
| String Formatting | Format date and time. |
| Module Exploration | Use the dir() function. |
| Context Manager | Automatically close files using with. |

## 16. Installation and Execution

### Step 1: Check Python Installation

Open Command Prompt and execute:

```cmd
python --version
```

### Step 2: Create Project Folder

```cmd
mkdir Multi-Utility-Toolkit
cd Multi-Utility-Toolkit
mkdir PR07
```

### Step 3: Create Required Files

Create the following files:

```text
main.py
PR07/__init__.py
PR07/file_operations.py
```

Keep __init__.py empty.

Paste the main program into main.py.

Paste the custom module code into file_operations.py.

### Step 4: Run Using Command Prompt

```cmd
python main.py
```

### Step 5: Run Using Jupyter Notebook

Install Jupyter Notebook if required:

```cmd
pip install notebook
```

Start Jupyter Notebook from the project root:

```cmd
jupyter notebook
```

Alternatively:

```cmd
python -m notebook
```

Create a Python notebook in the project root.

Copy the main program into a notebook cell.

Press Shift + Enter to execute the program.

Make sure the PR07 folder is accessible from the
notebook's working directory.

## 17. Main Menu Output

```text
================================
Welcome to Multi-Utility Toolkit
================================

Choose an option:

1. Datetime and Time Operations
2. Mathematical Operations
3. Random Data Generation
4. Generate Unique Identifiers (UUID)
5. File Operations (Custom Module)
6. Explore Module Attributes (dir())
7. Exit

================================
Enter your choice:
```

### Exit Program

```text
Enter your choice: 7

================================
Thank you for using the Multi-Utility Toolkit!
================================
```

## 18. Program Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Import Python Modules]
    B --> C[Display Main Menu]
    C --> D{Enter Choice}

    D -->|1| E[Date and Time Operations]
    D -->|2| F[Mathematical Operations]
    D -->|3| G[Random Data Generation]
    D -->|4| H[Generate UUID]
    D -->|5| I[Custom File Operations]
    D -->|6| J[Explore Module Attributes]
    D -->|7| K([Exit Program])
    D -->|Invalid| L[Display Error]

    E --> C
    F --> C
    G --> C
    H --> C
    I --> C
    J --> C
    L --> C
```

## 19. Exception Handling and Validation

| Error / Condition | Description |
|-------------------|-------------|
| ValueError | Handles invalid numeric or date input. |
| FileNotFoundError | Handles missing files during file operations. |
| FileExistsError | Handles creation of an existing file. |
| OSError | Handles other operating system file errors. |
| Invalid Menu Choice | Displays an error message. |
| Negative Factorial | Rejects negative factorial input. |
| Invalid Password Length | Rejects zero or negative length. |
| Negative Countdown | Rejects negative countdown seconds. |
| Invalid File Extension | Requires a .txt filename. |
| Undefined Tangent | Handles angles with near-zero cosine. |

### Exception Handling Example

```python
try:
    file_operations.create_file("demo.txt")

except FileNotFoundError:
    print("Error: File does not exist!")

except FileExistsError:
    print("Error: File already exists!")

except OSError:
    print("Error: Unable to access the file!")
```

## 20. Advantages

- Multiple utilities within one application.
- Simple menu-driven interface.
- Modular and reusable programming structure.
- Supports standard library and custom modules.
- Security-oriented password and OTP generation.
- Supports basic text file operations.
- Includes exception handling.
- No external database required.
- No third-party libraries required for script execution.
- Suitable for academic practical examinations.

## 21. Limitations

- Uses a command-line interface.
- File menu supports .txt filenames only.
- Write mode overwrites existing file content.
- File operations use the default system text encoding.
- No file editing or deletion menu.
- No password storage or OTP verification system.
- No graphical user interface.
- Negative geometric dimensions are not validated.
- Password generation does not guarantee that every
  character category appears in the generated password.
- Countdown timing may vary slightly due to execution delays.

## 22. Future Enhancements

- Develop a GUI using Tkinter.
- Add file deletion and renaming operations.
- Add file copying and moving operations.
- Add explicit UTF-8 file encoding.
- Implement password strength checking.
- Add OTP verification and expiration.
- Integrate NumPy for numerical calculations.
- Add scientific calculator functionality.
- Add currency and unit conversion.
- Improve input validation.
- Add logging and automated testing.
- Develop a web-based utility dashboard.

## 23. Learning Outcomes

After completing this project, students will understand:

- Python standard library modules.
- Custom module creation and importing.
- Python package structure.
- Date and time manipulation.
- Mathematical operations.
- Random number generation.
- Password and OTP generation.
- UUID generation.
- File handling modes.
- Module exploration using dir().
- Exception handling.
- Modular programming.
- Menu-driven application development.

## 24. Conclusion

The Multi-Utility Toolkit is a Python application that
combines multiple utility operations within a single
menu-driven system.

The project demonstrates the practical implementation of
Python modules, mathematical functions, random data
generation, UUID generation, custom modules, file handling
and exception handling.

It is suitable for college practical examinations,
laboratory assignments, academic projects and Python
programming practice.

---

Developed Using: Python 3

Project Type: Menu-Driven Utility Application

Development Environment: Jupyter Notebook
