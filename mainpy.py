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
#assigment operator 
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

#modulus find remainder 
'''
x=68
y=5
print(x%y)
'''

#exponentiation  (power)
'''
x = 5
y = 2
print(x**y)
'''
#floor division 
'''
x = 10.5
y = 5
print(x//y)
'''

# import math
# import numpy



#Comparison operators 
'''

x = 5
y = 5
print(x == y)#equal

x = 5
y = 5
print(x != y)#notequal

x = 5
y = 2
print( x > y)#greaterthan

x = 5
y = 10 
print(x < y)#lessthan

x = 5
y = 6
print(x >= y)#greatherthan or equal


x = 5 
y = 4
print(x <= y)#lessthan or equalthan

'''

#if else statement 

'''
a = int(input("enter first value : "))
b = int(input("enter second  value : "))
if a>b:
  print("a is greather than b")
else:
  print("b is greather than a")

'''

# Eligible for Voting

# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible for voting.")
# else:
#     print("You are not eligible for voting.")


#factorial number question  
# import math
# number = int(input("enter the value: "))
# result = math.factorial(number)
# print(f"factorial {number} is {result}")




#Loop
#while loop
#example 1
# i = 0
# while i < 10:
#   print(i)
#   i += 1 
#example 2
# i = 10
# while i < 110:
#     print(i)
#     i += 10
#example 3
# count = 0
# while (count<3):
#   count = count + 1
#   print("taleeb")

#For loop
# arr =[10,20,30,401,50,60 , "Taleeb" ]
# for i in arr:
#   print(i)

  #rangefunction
# for i in range(2,22,2):
#   print(i)



# arr = [1,2,3,4,5]
# i = 0
# while i < len(arr):
#     print(arr[i])
#     i += 1


# arr = [1,2,3,4,5]
# i = 0
# while i < 5:
#     print(arr[i])
#     i += 1


#Right aligned triangle 
# rows = 5 
# for i in range (1 , rows + 1 ):
#   print("*" * i)

#  #left aligned triangle
# rows = 5
# for i in range (1, rows + 1):
#   print(" "*(rows - i) + "*" * i)

# #pyramid pattern
# rows = 5
# for i in range (1,rows +1):
#   print(" " * (rows - i) + "*" * (2*i - 1))

# correct_password
'''
correct_password = "Taleeb123"
attempts = 3
while attempts > 0:
  entered = input("enter password : ")
  if entered == correct_password:
    print("Access granted .")
    break
  else:
    attempts -= 1
    print(f"Wrong password . Attemps left {attempts}")
'''

# for i in range(5,55,5):
#   print(i)


# for i in range(12,122,12):
#     print(i)

#function

#definition
#declaration
#parameter
#argument
'''
def sum(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter your choice : ")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if choice == "1":
    print("Result:", sum(a, b))
elif choice == "2":
    print("Result:", sub(a, b))
elif choice == "3":
    print("Result:", mul(a, b))
elif choice == "4":
    print("Result:", div(a, b))
else:
    print("Invalid choice")
'''



# number = int(input("enter a number : "))
# for i in range(1,11):
#   print(f"{number} * {i} = {number * i}")

#class : a class is a blueprint for creating objects.
#object : an object is an instance of a class.

#Object types

#list
#tuple
#set
#dictionary

#list
'''sample_list = [10, 20, 30, 40, 50]
for i in sample_list:
  print(i)
'''


#tuple
'''sample_tuple = (10, 20, 30, 40, 50)
for i in sample_tuple:
  print(i)'''


#set
'''sample_set = {10, 20, 30, 40, 50}
for i in sample_set:
  print(i)'''


#dictionary
'''sample_dict = {
    "name": "Taleeb",
    "age": 21,
    "city": "Rajasthan ",
    
}
for key, value in sample_dict.items():
  print(f"{key} : {value}")
'''

#list
'''sample = ["taleeb",30, True,2.4 , 1j ]
sample[4] = 100
print(sample)'''


'''sample = ["taleeb",30, True,2.4, 1j ]
# print(len(sample))
# print(type(sample)) 
print(sample[-2]) # accessing last element using negative index (right side index )
print(sample[1])# accessing  element (left side index is 0 )
'''


#list functions
#append function to add element to the end of the list.
'''LiveTech = [10,20,30,40,50]
LiveTech.append(60)
print(LiveTech)
'''
#insert function to add element at specific index.
'''LiveTech = [10,20,30,40,50]
LiveTech.insert(5,"end" )
print(LiveTech)'''

#extend function to add all elements from another list to the end of the current list.
'''a = [10, 20, 30, 40, 50]
b = [60, 70, 80, 90, 100]
a.extend(b)
print(a)'''

#remove function to remove the first occurrence of a specified element.
'''a = [10, 20, 30, 40, 50]
a.remove(50)
print(a)'''

#pop function to remove the element at the specified index.
'''a = [10, 20, 30, 40, 50]
a.pop(2)
print(a)'''

#delete function to remove the specified element.
'''a = [10, 20, 30, 40, 50]
del a[4]
print(a)
'''
#clear function to remove all elements from the list.
'''a = [10, 20, 30, 40, 50]
a.clear()
print(a)'''

#for loop to iterate over the elements of a list.
'''a = [10, 20, 30, 40, 50]
for i in a:
  print(i)'''

#while loop to iterate over the elements of a list.
'''a = [10, 20, 30, 40, 50]
i = 0
while i < len(a):
  print(a[i])
  i += 1'''


# #sort function to sort the elements of a list.
'''a = [ "taleeb", "Rahul", "Prakash", "Rajesh", "Anil"]
a = [5, 10, 30, 40, 50]
a.sort()#acending order by default
a.sort(reverse=True)# reverse=True to sort in descending order
print(a)'''

#Copying a list
'''a = [10, 20, 30, 40, 50]
b = a.copy()
print(b)'''

#join list elements 
# a = [10, 20, 30, 40, 50]
# b =[10, 20, 30, 40, 50]
# c = a + b
# print(c)

#groccery list and have some items in and all function to check if all items in the list are in the grocery list.
'''grocery = ["milk", "bread", "eggs", "tomatoes", "potatoes", "rice"]
grocery.append("chicken")
grocery.insert(2, "oranges")
grocery.extend(["carrots", "onions"])
grocery.remove("eggs")
grocery.sort()
del grocery[4]
print("Grocery List : ", grocery)'''

#tuple

# range function
'''a = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
print(a[4])# accessing element at index 4
print(a[2:5])# accessing elements from index 2 to 5 (exclusive)
print(a[:5])# accessing elements from index 0 to 5 (exclusive)
print(a[5:])# accessing elements from index 5 to the end (exclusive)
'''

#tuple change list
'''a = (10, 20, 30, 40, 50 , 60, 70, 80, 90, 100)
b = list(a)# converting tuple to list
b.append(110)
b.insert(2, 25)
b.extend([120, 130, 140])
b.remove(50)
del b[13]
c = tuple(b) # converting list back to tuple
print(type(c))
print(c)'''

# using count and index methods in tuple.
'''a = (10, 20, 30, 40, 10,  50)
b = a.count(10)# counting the number of times 10 appears in the tuple
b = a.index(50) # finding the index of the first occurrence of 50 in the tuple
print(b)'''





#sets and dictionary

#set operations
# a ={"taleeb", "Rahul", "Prakash", 0,1,True,False}
# print(type(a))
# print(len(a))
# print("taleeb" in a)
# a.add("kaif")
# a.update(["Anil", "Prakash", "riyaz"])
# a.remove("Prakash")
# a.discard("Anil")
# x = a.pop()
# print(x)
# b = {12,22,21, "rahul"}
# d = {"liveTech", "AI", "ML", "DL", "Data Science"}
# c = a.union
# c = a|b
# myset = a.union(b,d)
# print(myset)
# e = a.intersection(b)
# for x in a:
#   print(x)



#dict operations
# a = {"name" : "taleeb", "age" : 30, "city": "Delhi" }
# print(a)
# print(type(a))
# print(a["name"])
# b =a["age"]
# a["country"] = "India"
# print(a)
# b =a.items()
# print(b)
# if "name" in a:
#   print("name is present in the dictionary")
# else:
#   print("gender  is not present in the dictionary")


