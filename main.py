import csv
import os

FILE_NAME = "students.csv"


# Create CSV file
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll Number", "Name", "Marks"])


# Add Student
def add_student():
    try:
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        marks = float(input("Enter Marks: "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100!")
            return

        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                if row[0] == roll:
                    print("Roll Number already exists!")
                    return

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([roll, name, marks])

        print("Student added successfully!")

    except ValueError:
        print("Please enter valid marks!")
    except OSError as error:
        print("File error:", error)


# View Students
def view_students():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            next(reader)

            print("\nStudent Records:")
            found = False

            for row in reader:
                print(row)
                found = True

            if not found:
                print("No student records found.")

    except FileNotFoundError:
        print("Student file not found!")


# Search Student
def search_student():
    roll = input("Enter Roll Number: ")

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                if row[0] == roll:
                    print("Student Found!")
                    print("Name:", row[1])
                    print("Marks:", row[2])
                    return

            print("Student not found!")

    except FileNotFoundError:
        print("Student file not found!")


# Update Student
def update_student():
    roll = input("Enter Roll Number: ")
    records = []
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            header = next(reader)

            for row in reader:
                if row[0] == roll:
                    name = input("Enter New Name: ")
                    marks = float(input("Enter New Marks: "))

                    if not 0 <= marks <= 100:
                        print("Marks must be between 0 and 100!")
                        return

                    row[1] = name
                    row[2] = marks
                    found = True

                records.append(row)

        if found:
            with open(FILE_NAME, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(header)
                writer.writerows(records)

            print("Student updated successfully!")
        else:
            print("Student not found!")

    except ValueError:
        print("Please enter valid marks!")
    except (FileNotFoundError, OSError) as error:
        print("File error:", error)


# Delete Student
def delete_student():
    roll = input("Enter Roll Number: ")
    records = []
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            header = next(reader)

            for row in reader:
                if row[0] == roll:
                    found = True
                else:
                    records.append(row)

        if found:
            with open(FILE_NAME, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(header)
                writer.writerows(records)

            print("Student deleted successfully!")
        else:
            print("Student not found!")

    except (FileNotFoundError, OSError) as error:
        print("File error:", error)


# Main Menu
def main():
    create_file()

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
