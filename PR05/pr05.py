"""PR 05: OOP Wrapper — Employee Management System.

Red & White Skill Education — Python Practical Project (PR 05)

Demonstrates core Object-Oriented Programming concepts in Python:
- Multilevel Inheritance: Person -> Employee -> Manager
- Encapsulation: private attributes (__employee_id, __salary) with getters/setters & @property
- Constructor & Destructor: __init__ and __del__
- super() calls & Method Overriding (display)
- Polymorphism across Person, Employee, and Manager records
- Alternate Constructor (@classmethod from_dict)
- Operator Overloading (__eq__, __lt__, __gt__) comparing salaries
- Robust input validation & menu-driven console interface

Usage:
    python pr05.py          # Interactive menu-driven CLI
    python pr05.py --demo   # Automated demonstration of all OOP features
"""

from __future__ import annotations

import argparse
from typing import Dict, List


class Person:
    """Base class representing a person."""

    _destroyed_count: int = 0

    def __init__(self, name: str, age: int) -> None:
        clean_name = str(name).strip()
        if not clean_name:
            raise ValueError("Name cannot be empty.")
        if age <= 0:
            raise ValueError("Age must be a positive integer.")
        self.name: str = clean_name
        self.age: int = int(age)

    def display(self) -> None:
        """Display person details."""
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

    def __str__(self) -> str:
        return f"Person(name='{self.name}', age={self.age})"

    def __del__(self) -> None:
        # Track object cleanup silently so interactive output stays clean.
        type(self)._destroyed_count += 1


class Employee(Person):
    """Derived class representing an employee with encapsulated ID and salary."""

    def __init__(self, name: str, age: int, employee_id: str, salary: float) -> None:
        super().__init__(name, age)
        self.__employee_id: str = ""
        self.__salary: float = 0.0
        self.set_employee_id(employee_id)
        self.set_salary(salary)

    # Explicit getter/setter methods (traditional encapsulation)
    def get_employee_id(self) -> str:
        return self.__employee_id

    def set_employee_id(self, employee_id: str) -> None:
        clean_id = str(employee_id).strip()
        if not clean_id:
            raise ValueError("Employee ID cannot be empty.")
        self.__employee_id = clean_id

    def get_salary(self) -> float:
        return self.__salary

    def set_salary(self, salary: float) -> None:
        salary_val = float(salary)
        if salary_val < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = salary_val

    # Pythonic @property wrappers
    @property
    def employee_id(self) -> str:
        return self.get_employee_id()

    @employee_id.setter
    def employee_id(self, value: str) -> None:
        self.set_employee_id(value)

    @property
    def salary(self) -> float:
        return self.get_salary()

    @salary.setter
    def salary(self, value: float) -> None:
        self.set_salary(value)

    @classmethod
    def from_dict(cls, data: Dict[str, object]) -> "Employee":
        """Alternate constructor creating an Employee from a dictionary."""
        return cls(
            name=str(data["name"]),
            age=int(data["age"]),
            employee_id=str(data["employee_id"]),
            salary=float(data["salary"]),
        )

    def display(self) -> None:
        """Display employee details (overrides Person.display)."""
        super().display()
        print(f"Employee ID: {self.__employee_id}")
        print(f"Salary: ${self.__salary}")

    # Operator overloading for comparing salaries between employees
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Employee):
            return NotImplemented
        return self.__salary == other.__salary

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Employee):
            return NotImplemented
        return self.__salary < other.__salary

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Employee):
            return NotImplemented
        return self.__salary > other.__salary

    def __str__(self) -> str:
        return (
            f"Employee(name='{self.name}', age={self.age}, "
            f"employee_id='{self.__employee_id}', salary={self.__salary})"
        )


class Manager(Employee):
    """Derived class representing a manager inheriting from Employee."""

    def __init__(
        self, name: str, age: int, employee_id: str, salary: float, department: str
    ) -> None:
        super().__init__(name, age, employee_id, salary)
        clean_dept = str(department).strip()
        if not clean_dept:
            raise ValueError("Department cannot be empty.")
        self.department: str = clean_dept

    @classmethod
    def from_dict(cls, data: Dict[str, object]) -> "Manager":
        """Alternate constructor creating a Manager from a dictionary."""
        return cls(
            name=str(data["name"]),
            age=int(data["age"]),
            employee_id=str(data["employee_id"]),
            salary=float(data["salary"]),
            department=str(data["department"]),
        )

    def display(self) -> None:
        """Display manager details (overrides Employee.display)."""
        super().display()
        print(f"Department: {self.department}")

    def __str__(self) -> str:
        return (
            f"Manager(name='{self.name}', age={self.age}, "
            f"employee_id='{self.employee_id}', salary={self.salary}, "
            f"department='{self.department}')"
        )


class EmployeeManagementSystem:
    """Menu-driven controller managing Person, Employee, and Manager records."""

    def __init__(self) -> None:
        self.persons: List[Person] = []
        self.employees: List[Employee] = []
        self.managers: List[Manager] = []

    def _employee_id_exists(self, employee_id: str) -> bool:
        target = employee_id.strip().lower()
        existing_ids = {e.employee_id.lower() for e in self.employees} | {
            m.employee_id.lower() for m in self.managers
        }
        return target in existing_ids

    @staticmethod
    def _prompt_non_empty(prompt: str) -> str:
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print("Error: Value cannot be empty. Please try again.")

    @staticmethod
    def _prompt_positive_int(prompt: str) -> int:
        while True:
            raw = input(prompt).strip()
            try:
                val = int(raw)
                if val > 0:
                    return val
                print("Error: Please enter a positive integer.")
            except ValueError:
                print("Error: Invalid integer. Please try again.")

    @staticmethod
    def _prompt_non_negative_float(prompt: str) -> float:
        while True:
            raw = input(prompt).strip()
            try:
                val = float(raw)
                if val >= 0:
                    return val
                print("Error: Salary cannot be negative.")
            except ValueError:
                print("Error: Invalid number. Please enter a valid salary.")

    def create_person(self) -> None:
        print()
        name = self._prompt_non_empty("Enter Name: ")
        age = self._prompt_positive_int("Enter Age: ")
        person = Person(name, age)
        self.persons.append(person)
        print(f"\nPerson created with name: {person.name} and age: {person.age}.")

    def create_employee(self) -> None:
        print()
        name = self._prompt_non_empty("Enter Name: ")
        age = self._prompt_positive_int("Enter Age: ")
        emp_id = self._prompt_non_empty("Enter Employee ID: ")
        if self._employee_id_exists(emp_id):
            print(f"\nError: Employee ID '{emp_id}' already exists.")
            return
        salary = self._prompt_non_negative_float("Enter Salary: ")
        employee = Employee(name, age, emp_id, salary)
        self.employees.append(employee)
        print(
            f"\nEmployee created with name: {employee.name}, age: {employee.age}, "
            f"ID: {employee.employee_id}, and salary: ${employee.salary}."
        )

    def create_manager(self) -> None:
        print()
        name = self._prompt_non_empty("Enter Name: ")
        age = self._prompt_positive_int("Enter Age: ")
        emp_id = self._prompt_non_empty("Enter Employee ID: ")
        if self._employee_id_exists(emp_id):
            print(f"\nError: Employee ID '{emp_id}' already exists.")
            return
        salary = self._prompt_non_negative_float("Enter Salary: ")
        department = self._prompt_non_empty("Enter Department: ")
        manager = Manager(name, age, emp_id, salary, department)
        self.managers.append(manager)
        print(
            f"\nManager created with name: {manager.name}, age: {manager.age}, "
            f"ID: {manager.employee_id}, salary: ${manager.salary}, and department: {manager.department}."
        )

    def show_details(self) -> None:
        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")
        choice = input("Enter your choice: ").strip()

        print()
        if choice == "1":
            if not self.persons:
                print("No Person records found. Please create a Person first.")
                return
            for idx, record in enumerate(self.persons, start=1):
                if idx > 1:
                    print()
                print("Person Details:")
                record.display()
        elif choice == "2":
            if not self.employees:
                print("No Employee records found. Please create an Employee first.")
                return
            for idx, record in enumerate(self.employees, start=1):
                if idx > 1:
                    print()
                print("Employee Details:")
                record.display()
        elif choice == "3":
            if not self.managers:
                print("No Manager records found. Please create a Manager first.")
                return
            for idx, record in enumerate(self.managers, start=1):
                if idx > 1:
                    print()
                print("Manager Details:")
                record.display()
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

    def free_resources(self) -> None:
        """Clear stored references so destructors can release resources."""
        self.persons.clear()
        self.employees.clear()
        self.managers.clear()

    @staticmethod
    def _print_menu() -> None:
        print("Choose an operation:")
        print("1. Create a Person")
        print("2. Create an Employee")
        print("3. Create a Manager")
        print("4. Show Details")
        print("5. Exit")

    def run(self) -> int:
        print("--- Python OOP Project: Employee Management System ---\n")
        first_round = True
        while True:
            if not first_round:
                print("\n--- Choose another operation ---\n")
            first_round = False

            self._print_menu()
            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.create_person()
            elif choice == "2":
                self.create_employee()
            elif choice == "3":
                self.create_manager()
            elif choice == "4":
                self.show_details()
            elif choice == "5":
                self.free_resources()
                print("\nExiting the system. All resources have been freed.\n")
                print("Goodbye!")
                return 0
            else:
                print("\nInvalid choice. Please select a valid option (1-5).")


def run_demo() -> int:
    """Automated showcase of all OOP features implemented in PR 05."""
    print("--- Python OOP Project: Employee Management System (--demo) ---\n")

    person = Person("John Doe", 30)
    employee = Employee("Jane Smith", 28, "E123", 50000)
    manager = Manager("Alice Johnson", 40, "M456", 80000, "Sales")

    print(f"Person created with name: {person.name} and age: {person.age}.")
    print(
        f"Employee created with name: {employee.name}, age: {employee.age}, "
        f"ID: {employee.employee_id}, and salary: ${employee.salary}."
    )
    print(
        f"Manager created with name: {manager.name}, age: {manager.age}, "
        f"ID: {manager.employee_id}, salary: ${manager.salary}, and department: {manager.department}."
    )

    print("\n--- Polymorphic display() Output ---")
    for label, obj in [("Person", person), ("Employee", employee), ("Manager", manager)]:
        print(f"\n{label} Details:")
        obj.display()

    print("\n--- Encapsulation (Getters/Setters & @property) ---")
    print("Initial Employee salary via get_salary():", f"${employee.get_salary()}")
    employee.set_salary(55000)
    print("Updated Employee salary via @property   :", f"${employee.salary}")

    print("\n--- Alternate Constructor (@classmethod from_dict) ---")
    emp_from_dict = Employee.from_dict(
        {"name": "Bob Patel", "age": 32, "employee_id": "E789", "salary": 62000}
    )
    print(emp_from_dict)

    print("\n--- Inheritance & Type Checks ---")
    print("issubclass(Employee, Person) :", issubclass(Employee, Person))
    print("issubclass(Manager, Employee):", issubclass(Manager, Employee))
    print("isinstance(manager, Person)  :", isinstance(manager, Person))
    print("isinstance(manager, Employee):", isinstance(manager, Employee))

    print("\n--- Operator Overloading (Salary Comparison) ---")
    print(f"manager > employee  : {manager > employee} (${manager.salary} vs ${employee.salary})")
    print(f"employee < manager  : {employee < manager}")
    print(f"employee == manager : {employee == manager}")

    del emp_from_dict, manager, employee, person
    print("\nExiting the system. All resources have been freed.\n")
    print("Goodbye!")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="PR 05: OOP Wrapper — Employee Management System")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run automated demonstration of all OOP features.",
    )
    args = parser.parse_args()
    if args.demo:
        return run_demo()
    return EmployeeManagementSystem().run()


if __name__ == "__main__":
    raise SystemExit(main())
