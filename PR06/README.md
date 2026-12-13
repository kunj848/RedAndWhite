
# Personal Journal Manager

## 1. Project Introduction

The Personal Journal Manager is a menu-driven Python application
that allows users to create, view, search and delete personal
journal entries.

The application uses Python file handling to store journal
entries permanently in a text file. Each journal entry is
automatically recorded with the current date and time.

This project demonstrates Python file handling, functions,
exception handling, string manipulation, date and time
management and operating system operations.

## 2. Project Objectives

- Understand file handling in Python.
- Create and manage personal journal entries.
- Store data permanently in a text file.
- Automatically generate date and time.
- Search journal entries using keywords or dates.
- Perform file deletion using the OS module.
- Understand exception handling.
- Develop a menu-driven Python application.
- Validate user input.

## 3. Project Features

| Option | Feature | Description |
|--------|---------|-------------|
| 1 | Add New Entry | Store a journal entry with date and time. |
| 2 | View All Entries | Display all saved journal entries. |
| 3 | Search Entry | Search entries using keywords or dates. |
| 4 | Delete All Entries | Delete the journal file after confirmation. |
| 5 | Exit | Terminate the application. |

## 4. Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Programming language |
| Jupyter Notebook | Development environment |
| OS Module | File existence checking and deletion |
| Datetime Module | Generate current date and time |
| Text File | Permanent data storage |
| CLI | User interaction |

No external Python libraries are required.

## 5. Project Folder Structure

Personal-Journal-Manager/
│
├── personal_journal.py
├── Personal_Journal.ipynb
├── journal.txt
└── README.md

### File Description

- personal_journal.py: Main Python source code.
- Personal_Journal.ipynb: Optional Jupyter Notebook version.
- journal.txt: Stores journal entries automatically.
- README.md: Project documentation.

Note: journal.txt is automatically created when the user
adds the first journal entry. The script and notebook
filenames are suggested names.

## 6. Python Concepts Covered

| Concept | Implementation |
|---------|----------------|
| Variables | Store filename and user input. |
| Functions | Perform individual journal operations. |
| File Handling | Read and write journal entries. |
| Append Mode | Add entries without removing existing data. |
| Read Mode | Read stored journal entries. |
| With Statement | Automatically close opened files. |
| OS Module | Check and delete files. |
| Datetime Module | Generate timestamps. |
| String Functions | strip(), lower(), split() |
| Conditional Statements | if, elif and else |
| Looping Statements | while and for loops |
| Exception Handling | try and except |
| Boolean Variables | Track search results. |
| Break Statement | Exit the main menu loop. |
| Return Statement | Exit a function when input is invalid. |

## 7. Python Modules Used

### OS Module

The os module provides functionality for interacting
with the operating system.

```python
import os
```

Methods used:

| Method | Description |
|--------|-------------|
| os.path.exists() | Checks whether a file exists. |
| os.remove() | Deletes the specified file. |

### Datetime Module

The datetime module is used to obtain the current
date and time.

```python
from datetime import datetime

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
```

Example timestamp:

```text
2026-12-13 16:30:00
```

## 8. File Handling Modes

| Mode | Description |
|------|-------------|
| a | Append data to an existing file or create a new file. |
| r | Read data from an existing file. |

### Append Mode Example

```python
with open("journal.txt", "a", encoding="utf-8") as file:
    file.write("My first journal entry\n")
```

### Read Mode Example

```python
with open("journal.txt", "r", encoding="utf-8") as file:
    data = file.read()
    print(data)
```

## 9. Program Functions

| Function | Description |
|----------|-------------|
| add_entry() | Accept and save a new journal entry. |
| view_entries() | Read and display all journal entries. |
| search_entry() | Search entries using a keyword or date. |
| delete_entries() | Delete all journal entries after confirmation. |

## 10. Installation and Execution

### Step 1: Check Python Installation

Open Command Prompt and execute:

```cmd
python --version
```

### Step 2: Install Jupyter Notebook

```cmd
pip install notebook
```

### Step 3: Open Jupyter Notebook

```cmd
jupyter notebook
```

Alternatively:

```cmd
python -m notebook
```

### Step 4: Execute the Program

1. Open Jupyter Notebook in your browser.
2. Create a new Python 3 notebook.
3. Copy and paste the complete Python program.
4. Press Shift + Enter.
5. Select an option from the main menu.
6. Select option 5 to exit the application.

### Run Using Command Prompt

Save the program as personal_journal.py and execute:

```cmd
python personal_journal.py
```

## 11. Sample Program Output

### Main Menu

```text
Welcome to Personal Journal Manager!

Please select an option:
1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit

Enter your choice:
```

### Operation 1: Add a New Entry

```text
Enter your choice: 1

Enter your journal entry:
Today I learned Python file handling.

Entry added successfully!
```

### Operation 2: View All Entries

```text
Enter your choice: 2

Your Journal Entries:
--------------------------------
[2026-12-13 16:30:00]
Today I learned Python file handling.
```

### Operation 3: Search for an Entry

```text
Enter your choice: 3

Enter a keyword or date to search: Python

Matching Entries:
--------------------------------
[2026-12-13 16:30:00]
Today I learned Python file handling.
```

### Search Using Date

```text
Enter your choice: 3

Enter a keyword or date to search: 2026-12-13

Matching Entries:
--------------------------------
[2026-12-13 16:30:00]
Today I learned Python file handling.
```

### Operation 4: Delete All Entries

```text
Enter your choice: 4

Are you sure you want to delete all entries? (yes/no): yes

All journal entries have been deleted.
```

### Cancel Delete Operation

```text
Enter your choice: 4

Are you sure you want to delete all entries? (yes/no): no

Delete operation cancelled.
```

### Operation 5: Exit Program

```text
Enter your choice: 5

Thank you for using Personal Journal Manager.
Goodbye!
```

Note: These are illustrative outputs. Actual timestamps
depend on the system date and time.

## 12. Journal File Format

All entries are stored in journal.txt using the
following format:

```text
[2026-12-13 16:30:00]
Today I learned Python file handling.

[2026-12-13 17:00:00]
I completed my Python practical assignment.

[2026-12-13 18:00:00]
Today was a productive day.
```

Each entry contains:

- Current date.
- Current time.
- Journal message.
- Blank line separating entries.

## 13. Program Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Initialize journal filename]
    B --> C[Display Main Menu]
    C --> D{Enter Choice}

    D -->|1| E[Add New Entry]
    D -->|2| F[View All Entries]
    D -->|3| G[Search Entry]
    D -->|4| H[Delete All Entries]
    D -->|5| I([Exit Program])
    D -->|Invalid| J[Display Error]

    E --> K[Generate Timestamp]
    K --> L[Append Entry to File]
    L --> C

    F --> M[Read Journal File]
    M --> C

    G --> N[Search Keyword or Date]
    N --> C

    H --> O{Confirm Deletion}
    O -->|Yes| P[Delete Journal File]
    O -->|No| C
    O -->|Invalid| J
    P --> C

    J --> C
```

## 14. Exception Handling and Validation

| Condition | Program Response |
|-----------|------------------|
| FileNotFoundError | Displays file not found message. |
| Empty Journal Entry | Rejects empty journal entries. |
| Empty Search Keyword | Requests a valid keyword or date. |
| No Matching Entry | Displays no entries found message. |
| Invalid Menu Option | Requests a valid menu option. |
| Invalid Confirmation | Requests yes or no. |
| Missing Journal File | Informs the user that no file exists. |

### Exception Handling Example

```python
try:
    with open("journal.txt", "r", encoding="utf-8") as file:
        print(file.read())

except FileNotFoundError:
    print("Journal file does not exist.")
```

## 15. Advantages

- Simple and user-friendly interface.
- Easy to understand and execute.
- Persistent file-based data storage.
- Automatic date and time generation.
- Case-insensitive keyword searching.
- Date-based searching.
- Modular programming structure.
- Confirmation before deleting entries.
- No database required.
- No external libraries required.
- Suitable for beginner-level Python programming.

## 16. Limitations

- Supports single-line journal entry input.
- Does not support editing individual entries.
- Does not support deleting individual entries.
- Journal entries are stored in plain text.
- No password protection or encryption.
- No graphical user interface.
- No automatic backup functionality.
- Permission errors and other file I/O errors
  are not explicitly handled.

## 17. Future Enhancements

- Add password-based authentication.
- Implement journal encryption.
- Add edit and individual delete functionality.
- Support multiline journal entries.
- Add categories and tags.
- Implement mood tracking.
- Add automatic backup and restore.
- Export entries to PDF or CSV.
- Integrate SQLite database.
- Develop a graphical interface using Tkinter.
- Add AI-based journal summarization.

## 18. Privacy and Security

Journal entries are stored in an unencrypted local
text file. Anyone with access to the file may read
its contents.

Avoid uploading personal journal entries to public
GitHub repositories.

Create a .gitignore file and add:

```text
journal.txt
.ipynb_checkpoints/
__pycache__/
```

Deleting journal entries removes the journal file.
The application does not provide recovery or backup.

## 19. Learning Outcomes

After completing this project, students will understand:

- Python file handling operations.
- Reading and writing text files.
- Append and read file modes.
- Operating system module functions.
- Date and time management.
- User-defined functions.
- String manipulation.
- Exception handling.
- Input validation.
- Searching techniques.
- Menu-driven application development.
- Persistent data storage.

## 20. Conclusion

The Personal Journal Manager is a simple and effective
Python application for managing personal journal entries.

It demonstrates the practical implementation of file
handling, date and time management, operating system
operations, functions and exception handling.

This project is suitable for college practical examinations,
laboratory assignments, academic projects and beginner-level
Python programming practice.
