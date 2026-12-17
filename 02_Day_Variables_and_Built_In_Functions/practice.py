# Day 2: Variables and Built-In Functions
# Author: Viktor Syvak

# Variable naming
first_name = "Viktor"
last_name = "Syvak"
country = "Ireland"
city = "Dublin"
is_student = False

# Display variable values
print("First Name:", first_name)
print("Last Name:", last_name)
print("Country:", country)
print("City:", city)
print("Is Student:", is_student)


# Multiple variable assignment
first_name, last_name, country = "Viktor", "Syvak", "Ireland"

print("First Name:", first_name)
print("Last Name:", last_name)
print("Country:", country)


x = y = z = 10
print(x)
print(y)
print(z)


# Constants

PI = 3.14159
DAYS_IN_WEEK = 7
MONTHS_IN_YEAR = 12
WEEKS_IN_YEAR = 52

print("PI:", PI)
print("Days in a Week:", DAYS_IN_WEEK)

# Built-in Functions

print(len("Python"))

print(type(100))
print(type("Programming"))
print(round(15.4129, 2))

print(max(10, 25, 50, 75))
print(min(10, 25, 50, 75))

print(sum([10, 20, 30, 40]))

print(abs(-50))

# Type Conversion

# Integer to float
number = 100
converted_number = float(number)

print("Original value:", number)
print("Original type:", type(number))
print("Converted value:", converted_number)
print("Converted type:", type(converted_number))



# String to integer
number_string = "250"
number_integer = int(number_string)

print(number_integer)
print(type(number_integer))

# String to float
price_string = "19.99"
price_float = float(price_string)

print(price_float)
print(type(price_float))

# Integer to string
salary = 2800
salary_string = str(salary)

print(salary_string)
print(type(salary_string))

# Integer to Boolean
print(bool(1))
print(bool(0))


# User Input

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

print("Welcome,", first_name, last_name, "!")


# User Input and Type Conversion
age = int(input("Enter your age: "))

if age > 100 or age < 0:
    print("Invalid age entered. Please enter an age between 0 and 100.")
else:
    print("You are", age, "years old.")
    print("Your age next year:", age + 1)