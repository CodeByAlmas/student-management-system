students = {}

while True:
    print("\n--- Student Management System ---")
    print("A: Add Student")
    print("B: Update Marks")
    print("C: Search Student")
    print("D: Delete Student")
    print("E: Display All Students")
    print("F: Show Topper")
    print("G: Exit")

    choice = input("Enter your choice: ").upper()

    # Add student
    if choice == 'A':
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        students[name] = marks
        print(f"{name} added successfully.")

    # Update marks
    elif choice == 'B':
        name = input("Enter student name: ")
        if name in students:
            marks = int(input("Enter new marks: "))
            students[name] = marks
            print("Marks updated.")
        else:
            print("Student not found.")

    # Search student
    elif choice == 'C':
        name = input("Enter student name: ")
        print(students.get(name, "Student not found."))

    # Delete student
    elif choice == 'D':
        name = input("Enter student name: ")
        if name in students:
            del students[name]
            print("Student deleted.")
        else:
            print("Student not found.")

    # Display all
    elif choice == 'E':
        if students:
            for name, marks in students.items():
                print(f"{name}: {marks}")
        else:
            print("No records found.")

    # Show topper
    elif choice == 'F':
        if students:
            topper = max(students, key=students.get)
            print(f"Topper is {topper} with {students[topper]} marks.")
        else:
            print("No students available.")

    # Exit
    elif choice == 'G':
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")