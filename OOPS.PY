# 09/07/2025 - Wednesday
# Object-Oriented Programming (OOP) in Python

# class is used to define a blueprint for creating objects
# object is an instance of a class

'''class Main:
  x = 5 
  y = 10

o1 = Main() #object o1 is created
print(o1.x)   # Output: 5
print(o1.y)  # Output: 10
'''
#----------------------------------------------------------------------------------------------------------------------------

# class with constructor (constructor is a special method that runs as soon as an object is created __init__ method)
# self is a reference to the current instance of the class

# Example:
'''class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

p1 = Person("Taleeb", 21, "Sikar")  
print(p1.name)   # Output: Taleeb
print(p1.age)    # Output: 21
print(p1.city)   # Output: Sikar'''

#------------------------------------------------------------------------------------------------------

# Example:
'''class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, City: {self.city}"

p1 = Person("Taleeb", 21, "Sikar") 
print(p1)'''

#------------------------------------------------------------------------------------------------------
#Example :
'''class Laptop:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def __str__(self):
        return f"Brand : {self.brand} , Model : {self.model} , Price : {self.price}"

object1 = Laptop("Hp", "Victus", 600000)
print(object1)
'''
#------------------------------------------------------------------------------------------------------
 # DATE = 10/07/2025 - Thursday
# Example :
'''class Student:
    def __init__(self , name , marks , percentage  ):
        self.name = name
        self.marks = marks
        self.percentage = percentage

    def __str__(self):
      return f"{self.name} , {self.marks} , {self.percentage}"
    
p1 = Student("taleeb" , 85 , 80.5)
print(p1)'''
#-----------------------------------------------------------------------------------------------------
# Example : 
'''class student:
  def __init__(self, name, age, marks):
    self.name = name
    self.age = age
    self.marks = marks

  def display(self):
    print(f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}")

s1 = student("Taleeb", 21, 85)
s1.display()'''

#------------------------------------------------------------------------------------------------------
#Example : 
# EMI class for calculating simple interest
'''class emi:
  def __init__(self , customer_id  , Civil_score , Annual_income ): 
    self.customer_id = customer_id
    self.Civil_score = Civil_score
    self.Annual_income = Annual_income
  def is_eligible(self):
    if self.Civil_score >= 700 and self.Annual_income >= 1200000:
      return True
    else:
      return False

  def __str__(self):
    return f"Customer ID: {self.customer_id}, Civil Score: {self.Civil_score}, Annual Income: {self.Annual_income}"
person1 = emi(1456 , 750, 500000)
print(person1)
print(person1.is_eligible())'''


#------------------------------------------------------------------------------------------------------
#Example :
'''class bank :
  def __init__(self, Ac_name , Ac_number , Balance ):
    self.Ac_name = Ac_name
    self.Ac_number = Ac_number
    self.Balance = Balance
  def deposit(self , amount):
    self.Balance += amount
    return f"Deposit successful : Rs. {self.Balance}"
  
  def withdraw(self , amount):
    if amount > self.Balance:
      return "Insufficient Balance"
    else:
      self.Balance -= amount
      return f"Withdrawal successful : Rs. {self.Balance}"
s1 = bank("Taleeb" , 123456787, 50000)
print(s1.deposit(10000))
print(s1.withdraw(60000))
'''
#------------------------------------------------------------------------------------------------------
#Example :stock calculator class
'''class StockCalculator:
    def __init__(self, quantity, price):
        self.quantity = quantity
        self.price = price

    def get_quantity(self):
        return self.quantity

    def get_price(self):
        return self.price

    def total_cost(self):
        return self.quantity * self.price

s1 = StockCalculator(100, 50)
print("Quantity:", s1.get_quantity())
print("Price:", s1.get_price())
print("Total Cost:", s1.total_cost())
'''
#=======================================================================================================

#PRACTICE PROBLEMS:
# 1. Create a class Rectangle with length and width.
'''class rectangle:
  def __init__(self , length , width ):
    self.length = length
    self.width = width

  def area (self):
    return self.length * self.width
  
  def perimeter (self):
    return 2 * (self.length + self.width)

r1 = rectangle(13 , 15)
print("Area :" , r1.area())
print("Perimeter :" , r1.perimeter())'''

#=====================================================================================================
# 2. Create a class Circle with radius and calculate area and circumference.

'''class circle:
  def __init__(self , radius):
    self.radius = radius

  def area(self):
    return 3.14 * (self.radius ** 2)
  
  def circumference(self):
    return 2 * 3.14 * self.radius
  
c1 = circle(2)
print("Area :" , c1.area())
print("Circumference :" , c1.circumference())
'''
#=======================================================================================================
# 3. Create a class Car with attributes model , distance_travel , and fuel_used.

'''class car:
  def __init__(self , model , distance , fuel):
    self.model = model
    self.distance = distance 
    self.fuel = fuel

  def mileage(self):
    return self.distance / self.fuel

car1 = car("Range Rover" , 200 , 10 )
print("Mileage : ", car1.mileage(), "km/l")'''

#=====================================================================================================
# 4. Create a class Fan with attributes: brand, speed, is_on. 
'''class fan:
  def __init__(self , brand):
    self.brand = brand 
    self.speed = 0
    self.is_on = False

  def turn_on(self):
    self.is_on = True
    self.speed = 1
    print(f"{self.brand} fan is turned on at speed {self.speed} . ")
  
  def turn_off(self):
    self.is_on = False
    self.speed = 0
    print(f"{self.brand} fan is turned off .")

  def increase_speed(self):
    if self.is_on :
      self.speed += 1
      print(f"{self.brand} fan speed  increased to {self.speed} . ")
    else :
      print(f"{self.brand} fan is off. Turn it ON first .")

fan1 = fan("Panasonic")
fan1.turn_on()
fan1.increase_speed()
fan1.increase_speed()
fan1.turn_off()'''
#======================================================================================================
# 5. Create two objects of this class and display their details.
'''class student:
  def __init__(self , name , age ,marks ):
    self.name = name 
    self.age = age 
    self.marks = marks
  
  def __str__(self):
   return f" Name : {self.name} , Age : {self.age} , Marks : {self.marks}"

p1 = student("Taleeb" , 21 , 99)
p2 = student("kaif" , 20 , 36)

print(p1)
print(p2)'''
#=======================================================================================================
# 15/07/2025 
# Example : Encapsulation is a hiding of data from the outside world and exposing only the required information through methods.

'''class Account:
  def __init__(self , balance):
    self.__balance = balance

  def get_balance(self):
    return self.__balance
  
  def deposit(self ,amount ):
    self.__balance += amount

acc = Account(1000)
print(acc.get_balance())  
acc.deposit(5000)
print(acc.get_balance())  '''
#======================================================================================================
#Example : Polymorphism is a feature that allows you to treat objects of different classes in a similar way.
'''class Dog:
    def speak(self):
        print("Woof!")

class Cat:
    def speak(self):
        print("Meow!")

def animal_speak(animal):
    animal.speak()

dog = Dog()
cat = Cat()

animal_speak(dog)
animal_speak(cat)'''
#=============================================================================================
#example : Employee Management System.
'''class employee:
    def __init__(self, emp_name, emp_id, emp_salary, emp_experience):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.__emp_salary = emp_salary        # Private
        self.__emp_experience = emp_experience  # Private

    def get_name(self):
        return self.emp_name

    def get_id(self):
        return self.emp_id

    def get_salary(self):         
        return self.__emp_salary
    def set_salary(self):
        if self.__emp_salary < 0:
            print("Invalid salary")
        else:
            self.__emp_salary = self.__emp_salary

    def get_experience(self):      
        return self.__emp_experience

    def display_info(self):
        print(f"Employee Name: {self.emp_name}")
        print(f"Employee ID: {self.emp_id}")
        print(f"Employee Salary: {self.__emp_salary}")
        print(f"Employee Experience: {self.__emp_experience} ")

class Manager(employee):
    def __init__(self, emp_name, emp_id, emp_salary, emp_experience, department):
        super().__init__(emp_name, emp_id, emp_salary, emp_experience)
        self.department = department

    def display_info(self):  # Polymorphism (method overriding)
        print(f"===================")
        print(f"Manager Name: {self.get_name()}")
        print(f"Manager ID: {self.get_id()}")
        print(f"Manager Salary: {self.get_salary()}")
        print(f"Experience: {self.get_experience()} ")
        print(f"Department: {self.department}")

class developer(employee):
    def __init__(self, emp_name, emp_id, emp_salary, emp_experience, tech):
        super().__init__(emp_name, emp_id, emp_salary, emp_experience)
        self.tech = tech

    def display_info(self):
            print(f"===================")
            print(f"Developer Name: {self.get_name()}")
            print(f"Developer ID: {self.get_id()}")
            print(f"Developer Salary: {self.get_salary()}")
            print(f"Experience: {self.get_experience()} ")
            print(f"Technology: {self.tech}")

def main():
    emp = employee("Kaif", 1886, 120000, 5)
    mgr = Manager("Taleeb", 2004, 250000, 10, "CS")
    dev = developer("Rahul", 2005, 180000, 7, "Python")
    emp.display_info()
    print()
    mgr.display_info()
    print()
    dev.display_info()
    print()
main()'''
#==============================================================================================
# date : 16/07/2025 
# example : 
'''class Student:
    def __init__(self, name, age, roll_no, marks):
        # Private attributes
        self.__name = name
        self.__age = age
        self.__roll_no = roll_no
        self.__marks = marks

    # Getters
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def get_roll_no(self):
        return self.__roll_no

    def get_marks(self):
        return self.__marks

    # Setters
    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

    def set_marks(self, marks):  # Typo fixed: was set__marks
        self.__marks = marks

    def display(self):
        print(f"Name    : {self.__name}")
        print(f"Age     : {self.__age}")
        print(f"Roll No : {self.__roll_no}")
        print(f"Marks   : {self.__marks}")


class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self, name, age, roll_no, marks):
        student = Student(name, age, roll_no, marks)
        self.students.append(student)  # Typo fixed: self.student → self.students
        print(f"Student {name} added successfully")

    def view_student(self, roll_no):
        for student in self.students:
            if student.get_roll_no() == roll_no:
                student.display()
                return
        print("Student not found")

    def update_student(self, roll_no, name=None, age=None, marks=None):
        for student in self.students:
            if student.get_roll_no() == roll_no:
                if name:
                    student.set_name(name)
                if age:
                    student.set_age(age)
                if marks:
                    student.set_marks(marks)
                print(f"Student {roll_no} updated successfully")
                return
        print("Student not found")

    def delete_student(self, roll_no):
        for student in self.students:
            if student.get_roll_no() == roll_no:
                self.students.remove(student)
                print(f"Student {roll_no} deleted successfully")
                return
        print("Student not found")

    def display_all_students(self):
        if not self.students:
            print("No students found")
        else:
            print("\n--- All Students ---")
            for student in self.students:
                student.display()


# Main program
if __name__ == "__main__":
    student_manager = StudentManagement()

    while True:
        print("\n1. Add Student")
        print("2. View Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Display All Students")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter student name: ")
            age = int(input("Enter student age: "))
            roll_no = int(input("Enter student roll no: "))
            marks = int(input("Enter student marks: "))
            student_manager.add_student(name, age, roll_no, marks)

        elif choice == '2':
            roll_no = int(input("Enter student roll no: "))
            student_manager.view_student(roll_no)

        elif choice == '3':
            roll_no = int(input("Enter student roll no to update: "))
            name = input("Enter new name (press enter to skip): ")
            age_input = input("Enter new age (press enter to skip): ")
            marks_input = input("Enter new marks (press enter to skip): ")

            age = int(age_input) if age_input else None
            marks = int(marks_input) if marks_input else None

            student_manager.update_student(roll_no, name or None, age, marks)

        elif choice == '4':
            roll_no = int(input("Enter student roll no to delete: "))
            student_manager.delete_student(roll_no)

        elif choice == '5':
            student_manager.display_all_students()

        elif choice == '6':
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")'''

#=====================================================================================================
# date : 17/07/2025
# file handling is used to store data in a file and retrieve it when needed

# C-create 
# R-read
# U-update
# D-delete 

# r -read
# a - append
# w - write
# x - create
# t - text
# b - binary























































































