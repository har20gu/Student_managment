

import json   

# File where data will be saved
FILE_NAME = "students.json"

# ----------- Load Data -----------
def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []   # if file not found, return empty list


#  Save Data 
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


# Add Student
def add_student():
    students = load_data()

    name = input("Enter name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }

    students.append(student)
    save_data(students)

    print("Student added successfully!")


#  View Students
def view_students():
    students = load_data()

    if len(students) == 0:
        print("No students found.")
        return

    print("\n Student List:")
    for s in students:
        print(f"Name: {s['name']}, Roll: {s['roll']}, Marks: {s['marks']}")


# Search Student
def search_student():
    students = load_data()
    roll = input("Enter roll number to search: ")

    for s in students:
        if s["roll"] == roll:
            print("Student Found:")
            print(f"Name: {s['name']}, Marks: {s['marks']}")
            return

    print("Student not found.")


#  Delete Student
def delete_student():
    students = load_data()
    roll = input("Enter roll number to delete: ")

    new_list = [s for s in students if s["roll"] != roll]

    if len(new_list) == len(students):
        print("Student not found.")
    else:
        save_data(new_list)
        print("Student deleted successfully!")


#  Main Menu
def main():
    while True:
        
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")



main()