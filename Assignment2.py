# Number 1

# Python Program to Print hello meassage to users name

name= input("Enter your name: ")
print(f"Hello {name}")

# Number 2

# Python Program to compute the gross pay per hour

hours = int(input("Enter hours worked: "))
Rate_pay = float(input("Enter Rate per Hour: "))
Total_pay = (hours*Rate_pay)
print(f"Pay: {Total_pay}")

# Number 3

# Python Program to Compute expression of Width and Height

# Set the width and height variables
width = 17
height = 12.0

# Trancate the results of width divided by 2 while printing the data type of the result
result1 = width // 2
print(f"width // 2 {result1}", "Type: ", type(result1))

# Width divided by a float (2.0) while printing the data type of the result
result2 = width / 2.0
print(f"width / 2.0 = {result2}", "Type: ", type(result2))

# Width divided by 3 while printing the data type of the result
result3 = height / 3
print(f"height / 3 = {result3}", "Type:", type(result3))

# Performing arithmetic operations while printing the data type of the result
result4 = 1 + 2 * 5
print(f"1 + 2 * 5 = {result4}", "Type:", type(result4))