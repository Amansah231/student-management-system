# Student Management System

students = []  # List to store student records

# Function to add a student
def add_student():
    name = input("Enter name: ")
    roll_no = input("Enter roll number: ")
    course = input("Enter course: ")
    marks = input("Enter marks: ")
    
    students.append({
        "name": name,
        "roll_no": roll_no,
        "course": course,
        "marks": marks
    })
    
    print("✅ Student added successfully!\n")

# Function to display all students
def display_students():
    if not students:
        print("No records found.\n")
    else:
        for s in students:
            print(f"Name: {s['name']}")
            print(f"Roll No: {s['roll_no']}")
            print(f"Course: {s['course']}")
            print(f"Marks: {s['marks']}\n")

# Function to search for a student
def search_student():
    roll_no = input("Enter roll number to search: ")
    for s in students:
        if s['roll_no'] == roll_no:
            print("✅ Student found:")
            print(f"Name: {s['name']}")
            print(f"Roll No: {s['roll_no']}")
            print(f"Course: {s['course']}")
            print(f"Marks: {s['marks']}\n")
            return
    print("❌ Student not found.\n")

# Function to update a student
def update_student():
    roll_no = input("Enter roll number to update: ")
    for s in students:
        if s['roll_no'] == roll_no:
            s['name'] = input("Enter new name: ")
            s['course'] = input("Enter new course: ")
            s['marks'] = input("Enter new marks: ")
            print("✅ Student record updated!\n")
            return
    print("❌ Student not found.\n")

# Function to delete a student
def delete_student():
    roll_no = input("Enter roll number to delete: ")
    for s in students:
        if s['roll_no'] == roll_no:
            students.remove(s)
            print("✅ Student deleted successfully!\n")
            return
    print("❌ Student not found.\n")

# Main menu loop
while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    
    choice = input("Enter your choice (1-6): ")
    
    if choice == '1':
        add_student()
    elif choice == '2':
        display_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        update_student()
    elif choice == '5':
        delete_student()
    elif choice == '6':
        print("Exiting... Goodbye!")
        break
    else:
        print("❌ Invalid choice. Please try again.\n")

