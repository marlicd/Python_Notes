# Question One


# A Python Program for a simple calculator
A=int(input("Input the first number: "))
B=input("Input an operator(+,-,*,/): ")
C=int(input("Input the second number: "))

# Handling Addition
if B == '+':
    def addition(): #function to perform addition
        result = A + C
        print(f"The sum of {A} and {C} is {result}")
    addition()

# Handling Subtraction
if B == '-':
    def subtraction(): #function to perform subtraction
        result = A - C 
        print(f"The subtraction of {A} and {C} is {result}")
    subtraction()

# Handling Multiplication
if B == '*':
    def multiplication(): #function to perform multiplication
        result = A * C
        print(f"The multiplication of {A} and {C} is {result}")
    multiplication()

# Handling Division
if B == '/':
    def division(): #function to perform division
        result = A / C 
        print(f"The division of {A} and {C} is {result}")
    division()


# Question Two

# A Python Program to generate a random digit from 1 to 100
import random #Import a system that will generate a random character from parrameters
number = random.randint(1, 100) #Setting the parameter for the random system to choose a number from 1 to 100
print(f"Your random number is: {number}")


# Question Three

#A Python Program that calculates and prints the square root of a number using math.sqrt()
import math #Imports the module that we will use to calculate the square root of a number
number2 = float(input("Input a number to calculate the square root of: "))
result = math.sqrt(number2)
print(f"The square root of {number2} is {result}")