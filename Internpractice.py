#Variables & Input

# Question 1 : Take user input for name and college, then print: "Welcome [name] from [college]!"
'''
Name = str(input("Enter your name : "))
college = str(input("Enter your college name : "))
print(f"welcome {Name} from {college}")
'''
#Question 2 : Input two numbers and print their sum, difference, multiplication, and division 
'''
num1 = int(input(" Enter first value : "))
num2 = int(input("Enter ypur second value :  "))
print(f" Sum of two number : {num1+num2}")
print(f" Difference of two number : {num1-num2}")
print(f" Multiplication of two number : {num1*num2}")
print(f" Division  of two number : {num1/num2}")
'''
# Question 3 : Input a string and an integer, then print: "Your lucky number is [number], [name]".
'''
Number = int(input("Enter your lucky number : "))
Name = str(input("Enter your name : "))
print(f"Your lucky number {Number},{Name} ")
'''
# Question 4 : Store your name in a variable and print it 5 times using one print statement.
'''
name = "Taleeb"
print((name + " ") * 5)
'''
# Question 5 : Input marks of 3 subjects, calculate total and percentage, and print both.
'''
sub_1 = int(input(" Enter first subject marks : "))
sub_2 = int(input(" Enter second subject marks : "))
sub_3 = int(input(" Enter third subject marks : "))
total = sub_1+sub_2+sub_3
percentage = (total/300)*100
print(f"Total Marks : {total} ")
print(f"Percentage : {percentage}")
'''

# Arithmetic Operations
#Question 1 :Create a calculator program that performs +, -, *, /, and % on two user inputs.
'''
num1 = int(input(" enter your first value : "))
num2 = int(input(" enter your second  value : "))
print("1 : addtion ")
print("2 : subtraction ")
print("3 : multiplication ")
print("4 : division ")
choice = int(input("Enter your choice : "))
if choice == 1 :
  print("addition : " , num1+num2)
elif choice == 2 :
 print("subtraction : " , num1-num2)
elif choice == 3:
  print("multiplication : " , num1*num2)
elif choice == 4 : 
  print(" Division : " , num1/num2)
else :
  print("invalid choice .")
'''
#Question 2 : Input the length and breadth of a rectangle, and calculate its area.
'''
length = float(input("enter the length of rectangle : "))
breadth = float(input("enter the breadth of rectangle :  "))
area = length*breadth
print("Rectangle specifications ")
print("Length :", length , "Breadth : " , breadth , "Area : ", area)
'''
#Question 3 : . Input radius of a circle and calculate its area using 3.14 * r * r. 
'''
radius = float(input(" enter the radius of circle : "))
area = 3.14*radius*radius
print(f"Area of circle : {area}")
'''
# Question 4 : Input 4 numbers, calculate their average, and print the result. 
'''
num1 = int(input("enter the first number : "))
num2 = int(input("enter the second number : "))
num3 = int(input("enter the third number : "))
num4 = int(input("enter the fourth number : "))
average = (num1+num2+num3+num4)/4
print(f"Avegare : {average}")
'''
# Question 5 : Convert temperature from Celsius to Fahrenheit using formula: F = (C * 9/5) + 32.
'''
celsisus =float(input("enter the celsisus value : " ))
fahrenheit = (celsisus * 9/5) + 32
print(f"fahrenheit : {fahrenheit}")
'''
# For Loop 
# Question 1 :  Print numbers from 1 to 10 using a for loop.
'''
for i in range(1,11):
  print(i)
  '''
# Question 2 :Input a number n, and print all even numbers from 1 to n.
'''
n = int(input("enter a number : "))
print("Even numbers from 1 to", n, "are:")
for i in range (1,n+1):
  if i % 2 == 0 :
    print(i)
'''
# Question 3 : Print the multiplication table of a number entered by the user
'''
number = int(input("enter a number : "))
for i in range(1,11):
  print(f"{number} * {i} = {number * i}")
'''
# Question 4 : Print the sum of numbers from 1 to n.
'''
n = int(input("enter a number : "))
sum = 0
for i in range(1,n+1):
  sum += i
  print(f"Sum of numbers from 1 to {n} is : {sum}")
'''
# Question 5 : Input a word and print each character one by one using a for loop.
'''
word = input("enter a word : ")
for i in word:
  print(i)
'''
#While Loop
# Question 1 : Print numbers from 1 to 10 using a while loop.
'''
i = 1
while i <= 10:
  print(i)
  i += 1
'''
# Question 2 : Input a number and print its reverse using a while loop.
'''
n = int(input("Enter a number: "))
rev = 0
while n > 0:
    rev = rev * 10 + (n % 10)
    n = n // 10
print("Reversed number:", rev)
'''
# Question 3 :  Keep asking the user for input until they type 'exit'.
'''
while True:
  user_input = input("Enter something (type 'exit' to quit): ")
  if user_input == 'exit':
    break
  print(user_input)
'''
# Question 4 : Input a number and check if it's a prime number using a while loop.
'''
n = int(input("Enter a number: "))
if n <= 1:
  print(n, "is not a prime number")
else:
  for i in range(2, n):
    if (n % i) == 0:
      print(n, "is not a prime number")
      break
  else:
    print(n, "is a prime number")
    '''
# Question 5 :  Keep adding numbers until user enters 0. Then print the total sum.
'''
total_sum = 0
while True:
  num = int(input("Enter a number (0 to quit): "))
  if num == 0:
    break
'''

