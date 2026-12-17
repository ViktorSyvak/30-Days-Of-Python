# Day 2 - Independent Exercises
# Author: Viktor Syvak
# Date: 17/12/2026


# Exercise 1 - Variable Assignment
# Declare variables for your first name, last name,
# age, country, city and educational qualification.
# Display all the information.

first_name = input("Enter your first name:").strip().title()
last_name = input("Enter your last name:").strip().title()
age = int(input("Enter your age:"))
country = input("Enter your country: ")
city = input("Enter your city: ")
qualification = input("Enter your educational qualification: ")

# Display all the information

print("\n---------- Personal Profile ----------")
print()
print("First Name:", first_name)
print("Last Name:", last_name)
print("Age:", age)
print("Country:", country)
print("City:", city)
print("Educational Qualification:", qualification)


# Exercise 2 - Data Types
# Identify the data type of each variable
# declared in Exercise 1 using type().

print("\n---------- Data Types ----------")
print()

print("First Name:", type(first_name))
print("Last Name:", type(last_name))
print("Age:", type(age))
print("Country:", type(country))
print("City:", type(city))
print("Educational Qualification:", type(qualification))


# Exercise 3 - String Length
# Calculate the length of your first name
# and last name using len().
# Calculate their combined length.

print("\n---------- String Length ----------")
print() 

first_name_length = len(first_name)
last_name_length = len(last_name)
combined_length = first_name_length + last_name_length

print("First Name Length:", first_name_length)
print("Last Name Length:", last_name_length)
print("Combined Length:", combined_length)


# Exercise 4 - Multiple Variable Assignment
# Declare your country, city and occupation
# on a single line.
print("\n ---------- Multiple Variable Assignment ----------")
print() 

country, city, occupation = "Ireland", "Dublin", "Software Developer"

print("Country:", country)
print("City:", city)
print("Occupation:", occupation)


# Exercise 5 - Constants
# Declare constants for:
# - Days in a week
# - Months in a year
# - Weeks in a year (use 52)
# - PI
# Display their values.

print("\n -------- Constants ----------")
print() 

DAYS_IN_WEEK = 7
MONTHS_IN_YEAR = 12
WEEKS_IN_YEAR = 52
PI = 3.14159

print("Days in a Week:", DAYS_IN_WEEK)
print("Months in a Year:", MONTHS_IN_YEAR)
print("Weeks in a Year:", WEEKS_IN_YEAR)
print("PI:", PI)


# Exercise 6 - Built-in Functions
# Given the numbers 15, 30, 45, 60 and 75,
# calculate:
# - Minimum value
# - Maximum value
# - Sum
# - Average

print("\n ---------- Built-in Functions ----------")
print()

numbers = [15, 30, 45, 60, 75]

# Calculate minimum value
min_value = min(numbers)
print("Minimum Value:", min_value)

# Calculate maximum value
max_value = max(numbers)
print("Maximum Value:", max_value)

# Calculate sum
total_sum = sum(numbers)
print("Sum:", total_sum)

# Calculate average
average = total_sum / len(numbers)
print("Average:", average)


# Exercise 7 - Type Conversion
# Convert "250" into an integer.
# Convert "19.99" into a float.
# Convert 1500 into a string.
# Convert 1 and 0 into Boolean values.
# Display the converted values and their data types.

print("\n ---------- Type Conversion ----------")
print()

# String to Integer
number_string = "250"
number_integer = int(number_string)

print("Converted Integer:", number_integer)
print("Data Type:", type(number_integer))

# String to Float 
number_float = float("19.99")

print("Converted Float:", number_float)
print("Data Type:", type(number_float))

# Integer to String
number_integer = 1500
number_string = str(number_integer)

print("Converted String:", number_string)
print("Data Type:", type(number_string))

# Integer to Boolean 
print("Converted Boolean (1):", bool(1))
print("Data Type:", type(bool(1)))
print("Converted Boolean (0):", bool(0))
print("Data Type:", type(bool(0)))



# Exercise 8 - Personal Profile
# Ask the user to enter:
# - First name
# - Last name
# - Age
# - Country
# - City
#
# Display the information.
# Calculate the user's age next year.


# Exercise 9 - Age Validation
# Ask the user to enter their age.
# If the age is below 0 or above 100,
# display an invalid age message.
# Otherwise, display their age and age next year.
# Assume the user enters a whole number.


# Exercise 10 - Interactive Calculator
# Ask the user to enter two numbers.
#
# Calculate:
# - Addition
# - Subtraction
# - Multiplication
# - Division
#
# Assume the second number is not zero.


# Exercise 11 - Rectangle Calculator
# Ask the user to enter the length and width
# of a rectangle.
#
# Calculate:
# - Area
# - Perimeter


# Exercise 12 - Temperature Converter
# Ask the user to enter a temperature in Celsius.
# Convert the temperature into Fahrenheit.
#
# Formula: Fahrenheit = Celsius * 9 / 5 + 32


# Exercise 13 - Interactive Salary Calculator
# Ask the user to enter:
# - Weekly working hours
# - Hourly pay rate
#
# Calculate:
# - Weekly gross salary
# - Annual gross salary (52 paid weeks)
# - Average monthly gross salary
# - Total annual working hours


# Exercise 14 - Interactive Personal Budget
# Ask the user to enter:
# - Monthly income
# - Rent
# - Food expenses
# - Transport expenses
# - Subscription expenses
#
# Calculate:
# - Total monthly expenses
# - Monthly savings
# - Annual savings
# - Percentage of income saved
#
# Assume monthly income is greater than zero.


# Exercise 15 - Interactive Retail Profit Calculator
# Ask the user to enter:
# - Product quantity
# - Purchase price per product
# - Selling price per product
#
# Calculate:
# - Total purchase cost
# - Total sales revenue
# - Gross profit
# - Profit margin percentage
#
# Assume all products are sold and revenue is positive.