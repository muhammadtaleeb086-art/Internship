#Question 1



#Question: 1 Student Result Evaluator
#  Write a Python program that does the following:
#  Take input from the user for marks in 3 subjects (each out of 100).
#  Calculate the total marks and percentage.
#  Use assignment operators to update and store the total marks.
#  Use logical operators to check if the student has passed in all subjects (pass marks ≥ 35 in each 
# subject).
#  Use conditional (ternary) operator to print "Pass" if passed, otherwise "Fail".



#Question: 2 Employee Bonus Calculator
#  Write a Python program to calculate the final salary of an employee based on the following:
#  Take input for:
#  Basic salary
#  Years of experience
#  If experience is greater than or equal to 5 years, add a bonus of 10% of the basic salary.
#  If experience is less than 5 years, add a bonus of 5%.
#  Use arithmetic and assignment operators to calculate the bonus and final salary.
#  Use logical operator to check if the final salary is more than ₹50,000.
#  Use conditional operator to display "High Earner" if salary > 50000, else "Regular Earner"

#Assigment 
#Question 1
'''
sub1=int(input("enter your marks in subject 1 :" ))
sub2=int(input("enter your marks in subject 2 :" ))
sub3=int(input("enter your marks in subject 3 :" ))

Total_marks = sub1+sub2+sub3
percentage = (Total_marks/300)*100

result = "Pass" if (sub1 >= 35 and sub2 >= 35  and sub3 >= 35) else "Fail"

print(f"Total Marks : {Total_marks}")
print(f"Percentage : {percentage}")
print(f"Result : {result}")
'''
#Question 2 
'''
basic_salary = int(input("enter your basic salary: "))
experience = int(input("enter your experince :  "))

if experience >= 5 :
  bonus = (10/100)*basic_salary
else :
   bonus = (5/100)*basic_salary

final_salary = basic_salary + bonus

if final_salary >50000 :
   status = "High Earner"
else:
   status = "Regular Earner"

print(f"Bonus : {bonus}")
print(f"Final salary : {final_salary}")
print(f"Status : {status}")
'''

#question 3
# #print all items of list with the help of loop using function 
# def list_items(list):
#   for items in list:
#     print(items)
#     vechicles = ["BMW", "Toyota", "Ford", "Honda", "Mercedes"]
#     list_items(vechicles)

# list_items(vechicles)
  
# def show_list(my_list):  
#     for item in my_list:  
#         print(item)

# items = ["apple", "banana", "mango", "grapes"]

# show_list(items)

# Question 4: groccery list and have some items in and all function to check if all items in the list are in the grocery list.
'''grocery = ["milk", "bread", "eggs", "tomatoes", "potatoes", "rice"]
grocery.append("chicken")
grocery.insert(2, "oranges")
grocery.extend(["carrots", "onions"])
grocery.remove("eggs")
grocery.sort()
del grocery[4]
print("Grocery List : ", grocery)'''

#userinput grocery list , tuple  , quantiyty userinput for all items

#salary userinput expericence etc 

#grocery list from user input using tuple , list .
'''
shop_list = ["rice", "milk", "bread", "chicken", "butter", "salt", "sugar"]

user_list = []
print ("welcome to grocery store")
print("available items : ")
for item in shop_list:
  print(f"- {item}")

  while True:
    print("Enter your choice or 'done' to finish shopping")
    item = input("Enter what you want  : ")
    if item == "done":
      break
    if item in shop_list:
      qty = int(input("Enter quantity : "))
      user_list.append((item, qty))
      shop_list.remove(item)
      print(f"Added {item} * {qty} to your list")
else:
  print("Invalid item")
  final_order = (user_list)
print("your final order is : ")
for item, qty in final_order:
  print(f"- {item} * {qty}")
'''




# Question 5: grocery list and have some items in and all function to check if all items in the list are in the grocery list.
'''shop_items = {
    "Rice": 50,
    "Bread": 25,
    "Milk": 30,
    "Eggs": 5,
    "Butter": 40,
    "Salt": 10
}

order_list = []

def show_shop_menu():
    print("Welcome to  Grocery Shop")
    print("available items:")
    print("Item :   Price")
    print("_" * 20)
    for item, price in shop_items.items():
        print(f"{item} :   Rs.{price}")

def show_order():
    if not order_list:
        print(" Your cart is empty.")
    else:
        print(" Your current cart:")
        for item, qty in order_list:
            print(f"- {item} * {qty}")

while True:
    show_shop_menu()
   #  print("\nWhat would you like to do?")
    print("1. Add item to cart")
    print("2. Remove item from cart")
    print("3. Show my cart")
    print("4. Finalize order")
    print("5. Exit")

    choice = input("Enter choice (1-5): ")

    if choice == '1':
        item = input("Enter item name: ")
        if item in shop_items:
            qty = input("Enter quantity: ")
            order_list.append((item, qty))
            print(f" {item} * {qty} added to cart.")
        else:
            print(" Item not available in shop.")

    elif choice == '2':
        item = input("Enter item name to remove: ")
        for i in order_list:
            if i[0] == item:
                order_list.remove(i)
                print(" Item removed from cart.")
                break
        else:
            print(" Item not found in your cart.")

    elif choice == '3':
        show_order()

    elif choice == '4':
        if not order_list:
            print(" Your cart is empty! Add items first.")
        else:
            final_order = tuple(order_list)  # Making the list fixed (tuple)
            print(" Order finalized! ")
            print("Your Final Grocery :")
            for item, qty in final_order:
                print(f"- {item} x {qty}")
            break  

    elif choice == '5':
        print(" Exiting without saving cart.")
        break

    else:
        print(" Invalid choice. Try again.")
'''

# Question 6 : students management system using objects, list , tuple , dictionary,set, if else , function , variables, operation , loop .
# 1: add student
# 2: view student
# 3: marks & average
# 4: find topper
'''
students = {}
classes = set()
def add_student():
  name = input("Enter  student name : ")
  class_name = input("Enter class name : ")
  marks = int(input("Enter  marks (out of 100) : "))
  students[name] = {"class": class_name, "marks": marks}
  classes.add(class_name)
  print(f"{name} Student added successfully.\n")

def view_all():
    if not students:
      print("No students added yet.\n")
      return
    print("student list : ")
    for name , info in students.items():
      print(f"Name : {name}, Class : {info['class']}, Marks : {info['marks']}")

def avg_marks():
        if not students:
          print("No students added yet.\n")
          return
        total = sum(info["marks"] for info in students.values())
        avg = total / len(students)
        print(f"Average marks of all marks : {avg}")
def topper():
          if not students:
            print("No students added yet.\n")
            return
          max_marks = max(info["marks"] for info in students.values())
          topper = [name for name, info in students.items() if info["marks"] == max_marks]
          print(f"toppers(s): {topper}")
         
def main():
          while True:
            print("\nStudent Management System")
            print("1. Add Student")
            print("2. View Student")
            print("3. Marks & Average")
            print("4. Find Topper")
            print("5. Exit")
            choice = input("Enter choice (1-5): ")
            if choice == '1':
              add_student()
            elif choice == '2':
              view_all()
            elif choice == '3':
              avg_marks()
            elif choice == '4':
              topper()
            elif choice == '5':
              print("Exiting the system.")
              break
            else:
              print("Invalid choice. Please choose a valid option  .")

main()'''


# Question 7 :Hospital management system .


# 1: add patient
# 2: add doctor
# 3: view patient
# 4: view doctor
# 5: exit

'''
patient = {}
doctor = {}


def add_patient():
    name = input ("enter the patient name : ")
    age = int(input("enter the patient age :  "))
    diesese = (input("enter the number of diseases : "))
    patient[name] = {age:age, "diesese":diesese}
    print("patient added successfully")

def add_doctor():
    name = input("enter the doctor name :")
    experince = int(input("enter the doctor experience :  "))
    doctor[name] = {"experince":experince}
    print("doctor added successfully ")

def view_patient():
 if not patient:
    print("no patient added yet ")
    return
    print("patient list : ")
    for name, info in patient.items():
     print(f"Name : {name}, Age : {info['age']}, Diseases : {info['diesese']}")
    print("\n")

def view_doctor():
  if not doctor:
    print("no doctor added yet ")
    return
  print("doctor list : ")
  for name, info in doctor.items():
    print(f"Name : {name}, Experience : {info['experince']}")
    print("\n")


def main():
  while True:
    print("\nHospital Management System")
    print("1. Add Patient")
    print("2. Add Doctor")
    print("3. View Patient")
    print("4. View Doctor")
    print("5. Exit")
    choice = input("Enter choice (1-5): ")
    if choice == '1':
      add_patient()
    elif choice == '2':
      add_doctor()
    elif choice == '3':
      view_patient()
    elif choice == '4':
      view_doctor()
    elif choice == '5':
      print("Exiting the system.")
      break
    else:
      print("Invalid choice. Please choose a valid option  .")
main()
'''
# Questrion 8 : employee management system .
# 1. Add employee
# 2. View all  employee
# 4.delete employee
# 4. Exit

'''employee = {}
department = set()

def add_employee():
  name = input("Enter employee name :  ")
  age = int(input("enter employee age :"))
  salary = int(input("enter employee salary : "))
  department.add(input("Enter department name : "))
  employee[name] = {"age":age, "salary":salary , "department": department}
  print("Employee added successfully")

def view_employee():
 if not employee:
    print("No employee added yet .\n")
    return
 print("Employee list : ")
 for name, details in employee.items():
    print(f"Name : {name}")
    print(f"Age : {details['age']}")
    print(f"Salary : {details['salary']}")
    print(f"Department : {details['department']}")
    print("\n")
    print("Employee list end .\n")

def delete_employee():
  name = input("Enter employee name : ")
  if name in employee:
    del employee[name]
    print(f"{name} employee deleted successfully")
    return
    print(f"{name} employee not found")
    print("\n")
    
def main():
  while True:
    print("Employee Management System")
    print("1. Add employee")
    print("2. View all employee")
    print("3. Delete employee")
    print("4. Exit")
    choice = input("Enter choice (1-4): ")
    if choice == "1":
      add_employee()
      continue
    elif choice == "2":
      view_employee()
      continue
    elif choice == "3":
      delete_employee()
      continue
    elif choice == "4":
      print("Exiting the system.")
      break
main()'''

