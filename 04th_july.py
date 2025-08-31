students = {}
classes = set()


def add_student():
    name = input("Enter student name: ")
    class_name = input("Enter class name: ")
    marks = int(input("Enter Marks (out of 100) : "))
    students[name] = {"class": class_name, "marks": marks}
    classes.add(class_name)
    print(f'{name} added successfully.\n')


def view_all():
    if not students:
        print("No students added yet.\n")
        return
    print("Students Lists : ")
    for name, info in students.items():
        print(f"Name: {name}, Class: {info['class']}, Marks: {info['marks']}")


def avg_marks():
    if not students:
        print("No students added yet.\n")
        return
    total = sum(info["marks"] for info in students.values())
    avg = total / len(students)
    print(f"Average marks of all students: {avg}")


def topper():
    if not students:
        print("No students added yet.\n")
        return
    max_marks = max(info["marks"] for info in students.values())
    topper = [name for name, info in students.items() if info["marks"]
              == max_marks]
    print(f"Topper(s): {topper}")


def main():
    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Average Marks")
        print("4. Topper")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_all()
        elif choice == "3":
            avg_marks()
        elif choice == "4":
            topper()
        elif choice == "5":
            print("Exiting the system.\n")
            break
        else:
            print("Invalid choice. Please choose a valid option.\n")


main()