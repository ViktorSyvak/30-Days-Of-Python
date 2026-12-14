# Day 01 - Introduction to Python
Date: 14 December 2026
Author: Viktor Syvak

## What is Python?
Python is a high-level, general-purpose programming language. It's designed to be easy to read, write and understand.

Python can be used in different areas of technology, including:

- Software development 
- Web Development 
- Data analysis
- AI and ML 
- Automation and Scripting 
- Cloud Computing
- System administraton

My goal is to improve my Python programming skills and eventually develop practical applications independently.

## Python Syntax

Python syntax refers to the rules that need to be followed when writing Python code.

Python is case-sensitive and uses indentation to organise blocks of code. Compared to languages such as Java, Python generally requires less code to perform simple operations.

Example:

print("Hello, World!")

## Comments

Comments are used to explain code and make it easier to understand. Python ignores comments when executing a program.

Single-line comments begin with # symbol.

Example:

# Display a message
print("Hello, World!")

I used comments throughout my exercise to describe each programming task.


## Arithmetic Operators

Arithmetic operators are used to perform mathematical calculations.

Operator

Description

Example

Result

+

Addition

10 + 3

13

-

Subtraction

10 - 3

7

*

Multiplication

10 * 3

30

/

Division

10 / 3

3.333...

%

Modulus (remainder)

10 % 3

1

**

Exponentiation

10 ** 3

1000

//

Floor division

10 // 3

3

Example:

print(150 + 350)
print(500 - 275)
print(15 * 38)
print(27 % 4)
print(2 ** 10)

I practised using arithmetic operators to calulate salaries, expenses, savings and retail profits.


## Python Data Types
Data Types describe the kind of value being used in a Python program.

Data Type:      Python Name:            Example:
 
Integer             int                 100
Float               float               25.50
String              str             "Programming"
Boolean             bool          True or False
List                list         [1, 2, 3]
Tuple              tuple        {1, 2, 3}
Set                set          {1, 2, 3}
Dictionary        dict         {"name": "Viktor"}

Integers represent whole numbers, floats represent floating-point numbers, strings represent text and Booleans represent true or false values.

I will study more complex data structures in later lessons.


## Built-in Functions 

Built-in functions are functions that are already available in Python without importing additional libraries.


### Print()
The print() function is used to display information in the terminal.

print("Learning Python")
print(150 + 350)

It can also display text alongside the value of a variable.

weekly_earnings = 589
print("Weekly gross earnings:", weekly_earnings)

### type()

The type() function is used to identify the data type of a value or variable.

Example:

print(type(100))
print(type(25.50))
print(type("Programming"))
print(type(False))

Output:
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>

### round()

The round() function is used to round numerical values to a specified number of decimal places.

percentage = 48.214285714285715
print(round(percentage, 2))

Output:
48.21

This function is useful when working with percentages and displaying financial calculations.

## Variables

Variables are used to give names to values so that they can be accessed and reused throughout a program.

Python does not require the data type of a variable to be explicitly declared when assigning a value.

Example:

monthly_income = 2800
expenses = 1250
remaining_balance = monthly_income - expenses

print(remaining_balance)

Variables make programs easier to read, understand and modify.

## Variable Naming Conventions

Variable names should be meaningful and describe the values they represent.

Python commonly uses the `snake_case` naming convention, where words are separated using underscores.

Examples:

monthly_income = 2800
weekly_hours = 38
hourly_rate = 16.50
annual_salary = 32604

Rules for naming variables:

- Variable names cannot begin with a number.
- Variable names cannot contain spaces.
- Variable names are case-sensitive.
- Python keywords cannot be used as variable names.
- Meaningful names should be used instead of unnecessary abbreviations.

## Hardcoded Values vs Variables

Hardcoded values are values written directly into a program's calculations.

Example:

weekly_salary = 38 * 16.50

Although this works, using separate variables makes the program easier to maintain.

Weekly_hours = 38
hourly_rate = 16.50

weekly_salary = weekly_hours * hourly_rate

If the working hours or hourly rate change, I only need to update the relevant variable.

This is something I want to improve when developing future programs.

## Input-Process-Output Model

The Input-Process-Output (IPO) model is a simple approach to breaking down programming problems.

- Input: The information or values required by the program.
- Process: The calculations or operations performed on the information.
- Output: The results produced by the program.

Example:

# Input 
weekly_hours = 38
hourly_rate = 16.50

# Process
weekly_salary = weekly_hours * hourly_rate

# Output
print("Weekly salary:", weekly_salary)

For now, the input values are assigned manually. In future lessons, I will learn how to accept input directly from users.

## What I Learned Today
During my first day of independent Python learning, I revised several fundamental programming concepts.

I learned and practised:

- Writing and executing python programs.
- Using the Python interactive shell.
- Writing comments to explain code.
- Performing mathematical calculations.
- Identifying different Python data types.
- Using built-in functions.
- Creating and reusing variables.
- Using meaningful variable names.
- Breaking down problems into smaller steps.
- Applying programming to real-world financial and business calculations.
- Using a dedicated Conda environment for Python development.
- Using Git to manage my learning repository.

I also completed 15 supplementary programming exercises, including monthly savings, retail profit and salary calculations.

## Mistakes and Lessons Learned
Although my exercises were correct, I identified several areas where my code could be improved.

In some exercises, I used hardcoded values instead of declaring separate variables. While this produced the correct results, it could make the program more difficult to maintain in the future.

I also learned that displaying the numerical results without descriptive labels can make the output difficult to understand.

Percentage calculations can produce unnecessary decimal places, which can be improved using the round() function.

The main lesson I learned is that programming is not only about producing the correct result. It is also writing code that is readable, organised and easy to maintain.

## Topics to Improve
As I continue learning Python independently, I want to improve the following areas:

- Programming logic and problem-solving.
- Writing code independently.
- Using variables more effectively.
- Reducing unnecessary hardcoded values.
- Understanding Python error messages.
- Debugging and troubleshooting.
- Formatting program output.
- Accepting user input.
- Understanding additional built-in functions.
- Developing practical Python applications.

My main objective is to become more confident in programming and develop the ability to solve problems independently rather than relying on existing solutions.

## Learning Resources

- 30 Days of Python by Asabeneh Yetayeh
- Python Official Documentation
- Independent programming exercises