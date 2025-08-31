# Input/Output Functions

# Question 1 : Write a program that takes the user’s name and age as input and prints "Hello <name>, you will be <age+5> years old after 5 years."
'''Name = input( "Enter your name : ")
Age = int(input( "Enter your age : "))
future_age = Age + 5
print(f" Hello {Name} , you will be {future_age} year old after 5 year . ")'''

#Question 2 : Ask the user to enter two numbers and print their sum, difference, product, and division.
'''num1 = int(input( "Enter first number : "))
num2 = int(input( "Enter Second number : "))
sum = num1 + num2
difference = num1-num2
product = num1 * num2
division = num1/num2
print("-----------------------")
print(f"Sum of two number : {sum}")
print("-----------------------")
print(f"Difference of two number : {difference}")
print("-----------------------")
print(f"Product of two number : {product}")
print("-----------------------")
print(f"Division of two number : {division}")
print("-----------------------")'''

#Question 3 :Write a program that takes a string input and prints it in uppercase, lowercase, and reversed form.
'''text = str(input("Enter a string input :"))
print("Uppercase :" , text.upper())
print("lowercase : " ,text.lower())
print("reversed : ", text[::-1])'''

#Question 4 : Accept a list of numbers from the user in a single line (comma-separated), and print the largest and smallest number.
'''number = input("Enter numbers separated by commas: ")
number_list = [int(num) for num in number.split(",")]
print("Largest number is:", max(number_list))
print("Smallest number is:", min(number_list))'''
