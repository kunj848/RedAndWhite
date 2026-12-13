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