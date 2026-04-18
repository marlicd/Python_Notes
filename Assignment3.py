# Number 1 
# Python Program to generate a random number guessing game

import random

Random_number = random.randint(1,100)

Attempts = 5

while Attempts > 0:
    Guess = int(input("Guess the number between 1 and 100: "))

    if Guess == Random_number:
        print("Correct! You guessed the number.")
        break

    elif Guess < Random_number:
        print("The number is Higher")

    else:
        print("The number is Lower")

    Attempts = Attempts - 1
    print(f"Attempts left: {Attempts}")

if Attempts == 0:
    print(f"Game Over. The number was {Random_number}")

# Number 2

# Python Program for a simple calculator

First_number = float(input("Enter first number: "))
Operator = input("Enter operator (+,-,*,/): ")
Second_number = float(input("Enter second number: "))

if Operator == "+":
    Result = First_number + Second_number
    print(f"Answer: {Result}")

elif Operator == "-": # Using elif (else if) in order to Error handle using else
    Result = First_number - Second_number
    print(f"Answer: {Result}")

elif Operator == "*":
    Result = First_number * Second_number
    print(f"Answer: {Result}")

elif Operator == "/":
    Result = First_number / Second_number
    print(f"Answer: {Result}")

else:
    print("Invalid Operator")

# Number 3

# Python Program to check if a number is prime

Number = int(input("Enter a number: "))

i = 2  
Prime = True

# Keep checking divisibility while i is less than the numbe by looping
while i < Number:

    # Check if the number divides evenly by i
    if Number % i == 0:
        Prime = False

    ## Increase i by 1 to check the next number
    i = i + 1

if Prime == True:
    print(f"{Number} is a prime number")

else:
    print(f"{Number} is not a prime number")

# Number 4

# Python Program for multiplication table

# Prompt the user to enter a number
Number = int(input("Enter a number: "))

# Prompt the user to enter how many multiples to display
Multiples = int(input("Enter number of multiples: "))

# Loop from 1 up to the number of multiples entered
for i in range(1, Multiples + 1):

    # Multiply the number by the current value of i
    Result = Number * i

    # Print the multiplication result
    print(f"{Number} x {i} = {Result}")

# Number 5

# Python Program to calculate sum from 1 to n

# Prompt the user to enter a number
Number = int(input("Enter a number: "))

# Initialize Total to store the sum
Total = 0

# Loop from 1 up to the number entered
for i in range(1, Number + 1):

    # Add each number to the running total
    Total = Total + i

# Print the final sum
print(f"Sum = {Total}")