students = []


def add_student():
    name = input("Enter student name: ")
    class_name = input("Enter class name: ")
    marks = int(input("Enter marks (out of 100): "))
    students.append({"name": name, "class": class_name, "marks": marks})
    print(f"{name} added successfully.\n")


def view_all():
    if not students:
        print("No students added yet.\n")
        return
    print("\nStudent List:")
    for s in students:
        print(f"Name: {s['name']}, Class: {s['class']}, Marks: {s['marks']}")


def avg_marks():
    if not students:
        print("No students added yet.\n")
        return
    avg = sum(s['marks'] for s in students) / len(students)
    print(f"Average Marks: {avg:.2f}")


def topper():
    if not students:
        print("No students added yet.\n")
        return
    max_marks = max(s['marks'] for s in students)
    toppers = [s['name'] for s in students if s['marks'] == max_marks]
    print("Topper(s):", ", ".join(toppers))


while True:
    print("\n--- Student Management ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Average Marks")
    print("4. Topper")
    print("5. Exit")
    ch = input("Enter your choice: ")

    if ch == "1":
        add_student()
    elif ch == "2":
        view_all()
    elif ch == "3":
        avg_marks()
    elif ch == "4":
        topper()
    elif ch == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice.\n")
