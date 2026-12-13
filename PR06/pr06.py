import os
from datetime import datetime

filename = "journal.txt"


# 1. Add a new entry
def add_entry():

    entry = input("Enter your journal entry:\n")

    if entry.strip() == "":
        print("Journal entry cannot be empty!")
        return

    # Get current date and time
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Open file in append mode
    with open(filename, "a", encoding="utf-8") as file:
        file.write("[" + timestamp + "]\n")
        file.write(entry + "\n\n")

    print("Entry added successfully!")


# 2. View all entries
def view_entries():

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = file.read()

            if data.strip() == "":
                print("No journal entries found.")
            else:
                print("\nYour Journal Entries:")
                print("--------------------------------")
                print(data)

    except FileNotFoundError:
        print("Error: The journal file does not exist.")
        print("Please add a new entry first.")


# 3. Search for an entry
def search_entry():

    keyword = input("Enter a keyword or date to search: ")

    if keyword.strip() == "":
        print("Please enter a valid keyword or date.")
        return

    try:
        with open(filename, "r", encoding="utf-8") as file:

            data = file.read()
            entries = data.split("\n\n")

            found = False

            for entry in entries:

                if keyword.lower() in entry.lower():

                    if not found:
                        print("\nMatching Entries:")
                        print("--------------------------------")

                    print(entry)
                    print()
                    found = True

            if not found:
                print("No entries were found for:", keyword)

    except FileNotFoundError:
        print("No journal entries found.")
        print("Please add a new entry first.")


# 4. Delete all entries
def delete_entries():

    if os.path.exists(filename):

        confirm = input(
            "Are you sure you want to delete all entries? (yes/no): "
        )

        if confirm.strip().lower() == "yes":

            os.remove(filename)

            print("All journal entries have been deleted.")

        elif confirm.strip().lower() == "no":
            print("Delete operation cancelled.")

        else:
            print("Invalid input. Please enter yes or no.")

    else:
        print("No journal entries to delete.")


# 5. Main menu
print("Welcome to Personal Journal Manager!")

while True:

    print("\nPlease select an option:")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_entry()

    elif choice == "2":
        view_entries()

    elif choice == "3":
        search_entry()

    elif choice == "4":
        delete_entries()

    elif choice == "5":
        print("Thank you for using Personal Journal Manager.")
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
        print("Please select a valid option from the menu.")