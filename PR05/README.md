# PR05: OOP Wrapper — Employee Management System

A menu-driven Python Object-Oriented Programming (OOP) application developed for **Red & White Skill Education — PR. 5 OOP Wrapper**.

It models an **Employee Management System** using a multilevel inheritance hierarchy (`Person` → `Employee` → `Manager`), encapsulation, `super()` calls, method overriding, polymorphism, destructors, operator overloading, and robust input validation — using only the Python standard library (zero external dependencies).

---

## Project Objectives

- Design and implement a clean multilevel inheritance hierarchy (`Person` → `Employee` → `Manager`).
- Protect sensitive employee attributes (`__employee_id`, `__salary`) using encapsulation with getter/setter methods and `@property` descriptors.
- Reuse parent logic via `super()` and override `display()` across subclasses for polymorphic output.
- Demonstrate alternate constructors (`@classmethod from_dict`), operator overloading (`__eq__`, `__lt__`, `__gt__`), and explicit resource cleanup (`__del__`).
- Provide an interactive, validated menu-driven console interface matching the PR 05 specification.

---

## OOP Concepts Implemented

| Concept | Implementation in `pr05.py` |
|---|---|
| **Multilevel Inheritance** | `Person` → `Employee(Person)` → `Manager(Employee)` |
| **Constructor & Destructor** | `__init__()` initializes validated attributes; `__del__()` tracks object cleanup silently via `_destroyed_count` |
| **Encapsulation** | Private attributes `__employee_id` and `__salary` exposed through `get_*`/`set_*` methods and `@property` getters/setters |
| **`super()` Keyword** | Child classes invoke `super().__init__(...)` and `super().display()` |
| **Method Overriding** | `Employee.display()` extends `Person.display()`; `Manager.display()` extends `Employee.display()` |
| **Polymorphism** | `show_details()` calls `record.display()` uniformly on each object type |
| **Alternate Constructor** | `@classmethod from_dict(cls, data)` constructs `Employee` / `Manager` from dictionaries |
| **Operator Overloading** | `__eq__`, `__lt__`, and `__gt__` compare salaries between `Employee` / `Manager` instances |
| **Type Checks** | Verified via `issubclass()` and `isinstance()` in `--demo` mode |
| **Controller Class** | `EmployeeManagementSystem` separates menu flow, validation, and in-memory record management |

---

## Class Diagram

```mermaid
classDiagram
    class Person {
        +str name
        +int age
        +display()
        +__str__()
        +__del__()
    }

    class Employee {
        -str __employee_id
        -float __salary
        +get_employee_id() str
        +set_employee_id(employee_id)
        +get_salary() float
        +set_salary(salary)
        +employee_id property
        +salary property
        +from_dict(data) Employee
        +display()
        +__eq__(other) bool
        +__lt__(other) bool
        +__gt__(other) bool
    }

    class Manager {
        +str department
        +from_dict(data) Manager
        +display()
        +__str__()
    }

    class EmployeeManagementSystem {
        +list persons
        +list employees
        +list managers
        +create_person()
        +create_employee()
        +create_manager()
        +show_details()
        +free_resources()
        +run()
    }

    Person <|-- Employee
    Employee <|-- Manager
    EmployeeManagementSystem --> Person
    EmployeeManagementSystem --> Employee
    EmployeeManagementSystem --> Manager
```

---

## Project Structure

```text
PR05/
├── pr05.py      # Complete OOP Employee Management System (interactive CLI + --demo mode)
└── README.md    # Project documentation, class diagram, assumptions & walkthrough
```

---

## Input Validation & Error Handling

| Scenario | Program Behavior |
|---|---|
| Empty `Name`, `Employee ID`, or `Department` | Prints error message and re-prompts |
| Non-integer or non-positive `Age` (`<= 0`) | Prints error message and re-prompts |
| Non-numeric or negative `Salary` (`< 0`) | Prints error message and re-prompts |
| Duplicate `Employee ID` (across Employees & Managers) | Rejects entry with clear case-insensitive duplicate error |
| Viewing details when no records exist | Prints helpful prompt to create a record first |
| Invalid main menu or submenu choice | Displays clear error message and returns to menu |

---

## Assumptions

- Records are stored in memory for the lifetime of the running session; exiting via Option `5` clears all references to free resources.
- `Employee ID` values are treated as unique (case-insensitively) across both `Employee` and `Manager` records since `Manager` inherits from `Employee`.
- Multiple records of each type (`Person`, `Employee`, `Manager`) can be created and displayed in a single session.
- Salary is stored and formatted as a floating-point USD value (e.g., `$50000.0`) to match the PR 05 specification console output.
- Destructor (`__del__`) tracks freed objects silently so interactive prompts remain uncluttered.

---

## Verified Example Console Interaction

```text
--- Python OOP Project: Employee Management System ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit

Enter your choice: 1

Enter Name: John Doe
Enter Age: 30

Person created with name: John Doe and age: 30.

--- Choose another operation ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit

Enter your choice: 2

Enter Name: Jane Smith
Enter Age: 28
Enter Employee ID: E123
Enter Salary: 50000

Employee created with name: Jane Smith, age: 28, ID: E123, and salary: $50000.0.

--- Choose another operation ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit

Enter your choice: 3

Enter Name: Alice Johnson
Enter Age: 40
Enter Employee ID: M456
Enter Salary: 80000
Enter Department: Sales

Manager created with name: Alice Johnson, age: 40, ID: M456, salary: $80000.0, and department: Sales.

--- Choose another operation ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit

Enter your choice: 4

Choose details to show:
1. Person
2. Employee
3. Manager
Enter your choice: 2

Employee Details:
Name: Jane Smith
Age: 28
Employee ID: E123
Salary: $50000.0

--- Choose another operation ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit

Enter your choice: 5

Exiting the system. All resources have been freed.

Goodbye!
```

---

## How to Run

### Requirements
- **Python 3.8+** (standard library only — no `pip install` needed).

### Run Interactive Program
```bash
python PR05/pr05.py
```

### Run Automated OOP Showcase (`--demo`)
```bash
python PR05/pr05.py --demo
```

---

## Author

- **GitHub:** [@kunj848](https://github.com/kunj848)
- **Coursework:** Red & White Skill Education — Python Practical Project (`PR 05`)
