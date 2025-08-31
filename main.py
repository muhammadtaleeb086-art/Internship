#Question
#name = "taleeb"
#age = 21
#print(f"my name is {name} and my age is {age}")



#taking an input from user

#integer
#num1 = int("input(enter the first value :)")
#num2 = int("input(enter the second  value :)")

#print(f'the addtion of two number {num1+num2}')


#string 
#name2 = str(input("enter the second name  :"))
#print(name1,name2)





#mini banking system 

'''

userName = input("Enter your Name: ")
print("Hello", userName)


Amount = 50000
print(f"You have a certain amount of Rs {Amount}")

print("Options: deposit / withdraw")
trans_type = input("Enter transaction type: ")

trans_amt = int(input("Enter amount: "))

is_deposit = trans_type == "deposit"    
is_withdraw = trans_type == "withdraw"  

Update_Amount = Amount + (is_deposit * trans_amt) - (is_withdraw * trans_amt)
print(f"Transaction done. Updated Balance: Rs {Update_Amount}")

'''


#Datatype
# integer = number
# float = decimal number
# String = alphabet letter 
# boolean = true or false

# objects type ( container)
# list =  
# tuple =
# dictionary =
# set =

# complex = combination = alpabet+number(like: , j ) 
# bytes = storage (size = 4, 8 ,16, 32...,256) # 1  byte = 8 bit ***
# Nonetype = null type jaha valie nahi 

#function
# range =


  #assigment Question 
# a=1
# print(type(a))

# pi=3.12
# print(type(pi))

# name="taleeb"
# print(type(name))

# c=True
# print(type(c))

# equation=1j
# print(type(equation))

# taleeb=None
# print(type(taleeb))


#***cast typing***

 #example 1
#int
# a=155
# #float
# b=float(a)
# print(b)
 
 #example 2
# #float
# a=1.22
# #int
# b=int(a)
# print(b)



#calculating percentage 

# total_marks = 500
# sub_1 = int(input("enter first subject marks - "))
# sub_2 = int(input("enter second subject marks - "))
# sub_3 = int(input("enter third subject marks - "))
# sub_4 = int(input("enter four subject marks - "))
# sub_5 = int(input("enter five subject marks - "))
# percentage = (sub_1+sub_2+sub_3+sub_4+sub_5)/total_marks*100
# print(f"total percentage of all subject {percentage}" )



#operators
# a = 10
# a += 5 #10+5
# print(a)

# b = 10
# b -= 5 #10-5
# print(b)

# c = 10
# c *= 5 #10*5
# print(c)


# d = 10
# d /= 5 #10/5
# print(d)

#functiion is a block of code which performs a specific task.

'''def main():
  return "Hello, World!"

print(main())

'''

#modules are a collection of functions and variables which can be imported in different files.
#package is a collection of modules.

# example of importing a module                                                     
'''import calcu
print(calcu.add(5, 7))
print(calcu.subtract(10,5))'''


#example of importing a function from a module
'''import math 

print(math.sqrt(25))
print(math.pi)
print(math.degrees(5))
print(math.radians(120))
print(math.sin(60))
print(math.cos(60))
print(math.tan(90))
print(math.factorial(10))
'''
#example of importing a variable from a module
'''import random

print(random.randint(1, 5))
print(random.random())
print(random.random() * 100)
list = [1, 4, True, 800, "python", 27 , "hello"]
print(random.choice(list))'''



#installed numpy library for mathematical operations
#installed pandas library for data manipulation and analysis
#installed seaborn library for data visualization
#installed matplotlib library for data visualization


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
 
#-----------------------------------------------------------------------------------------------------
# r = read mode
'''a = open("demo.txt" , "r")
print(a.read())
print(a.readline())
print(a.readlines())
'''
# w = write
'''a = open("demo.txt" , "w")
a.write("we are from india ")
a.close
'''
# a = append
'''a = open("demo.txt" , "a")
a.write("  and i am from sikar in india  ")
a.close'''

#loop in files
'''with open("demo.txt" , "r") as a:
  for i in a:
    print(i)'''

#os.remove = delete file
'''import os
if os.path.exists("demofile.txt"):
  os.remove("demofile.txt")
else:
  print("The file does not exist")'''

# remove folder
'''import os
os.rmdir("Practice problem")'''

#======================================================================================
#DATE = 18/07/25
#Error handling is used to handle the errors that occur during the execution of a program.
# It is used to prevent the program from crashing when an error occurs.

#-------------------------------------------------------------------------------------
#EXAMPLE :
'''
try :
  n = 0
  res = 50/n
except ZeroDivisionError:
  print("Error: Division by zero is not allowed")
except ValueError:
  print("Error: Invalid input")
else:
  print("Result: ", res)
finally:
  print("This will always be executed")'''

#-------------------------------------------------------------------------------------
#Data Base
#A database is a collection of data that is stored in a way that makes it easy to access
#SQL is a language used to manage relational databases. It is used to perform various operations on the data in a database.
# SQL is row ,colum format and NoSQL is document ,key value format.
                          
#=========================================================================



