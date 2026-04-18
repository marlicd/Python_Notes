# Number 1

# Python Program to determine whether a number is positive or negative

# Define a function to check the number
def check_number(Number):

    # Check if the number is greater than zero
    if Number > 0:
        print("The number is Positive")

    # Check if the number is less than zero
    elif Number < 0:
        print("The number is Negative")

    # If number is neither positive nor negative, it is zero
    else:
        print("The number is Zero")


# Prompt the user to enter a number
Number = int(input("Enter a number: "))

# Call the function
check_number(Number)

# Number 2

# SQUARE
# Python Program to calculate area of a square

# Define a function to calculate area of a square
def area_of_square(side_length):

    # Formula for area of square
    Area = side_length * side_length

    # Return the result
    return Area


# Prompt user to enter side length
Side = float(input("Enter side length: "))

# Print the result
print(f"Area of Square = {area_of_square(Side)}")

# CIRCLE

# Python Program to calculate area of a circle

# Define a function to calculate area of a circle
def area_of_circle(radius):

    # Use value of pi
    Pi = 3.142

    # Formula for area of circle
    Area = Pi * radius * radius

    # Return the result
    return Area


# Prompt user to enter radius
Radius = float(input("Enter radius: "))

# Print the result
print(f"Area of Circle = {area_of_circle(Radius)}")

# RECTANGLE

# Python Program to calculate area of a rectangle

# Define a function to calculate area of rectangle
def area_of_rectangle(length, width):

    # Formula for area of rectangle
    Area = length * width

    # Return the result
    return Area


# Prompt user for length and width
Length = float(input("Enter length: "))
Width = float(input("Enter width: "))

# Print the result
print(f"Area of Rectangle = {area_of_rectangle(Length, Width)}")

# Number 3 

# Python Program to calculate grade

# Define function to calculate grade
def calculate_grade(Score):

    # Check for grade A
    if Score >= 90 and Score <= 100:
        return "A"

    # Check for grade B
    elif Score >= 80 and Score <= 89:
        return "B"

    # Check for grade C
    elif Score >= 70 and Score <= 79:
        return "C"

    # Check for grade D
    elif Score >= 60 and Score <= 69:
        return "D"

    # Any score below 60 is grade F
    else:
        return "F"


# Prompt user to enter score
Score = int(input("Enter your score: "))

# Print the grade returned by the function
print(f"Grade = {calculate_grade(Score)}")

