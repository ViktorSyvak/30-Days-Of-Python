# Day 1 - Independent Exercises
# Author: Viktor Syvak
# Date: 14/12/2026

# Exercise 1:
# Print your full name.
print("Viktor Syvak")

# Exercise 2
# Print your country and educational qualification.
print("Country: Ireland")
print("Qualification: Bachelor's Degree in Computer Science")

# Exercise 3
# Add 150 and 350.
print(150 + 350)

# Exercise 4
# Subtract 275 from 500.
print(500 - 275)

# Exercise 5
# Multiply 15 by 38.
print(15 * 38)

# Exercise 6
# Divide 250 by 5.
print(250 / 5)

# Exercise 7
# Find the remainder of 27 divided by 4.
print(27 % 4)

# Exercise 8
# Calculate 2 raised to the power of 10.
print(2 ** 10)

# Exercise 9
# Identify the data types of:
# 100, 25.50, "Programming", False
print(type(100)) # Integer
print(type(25.50)) # Float
print(type("Programming")) # String
print(type(False)) # Boolean

# Exercise 10
# Calculate weekly gross earnings for someone
# working 38 hours at 15.50 euros per hour.
weekly_earnings = 38 * 15.50
print("Weekly gross earnings:", weekly_earnings)

# Exercise 11
# Calculate annual gross earnings based on
# 52 paid weeks.
annual_earnings = weekly_earnings * 52
print("Annual gross earnings:", annual_earnings)

# Exercise 12
# Calculate the remaining balance after
# subtracting 1250 euros in expenses
# from a monthly income of 2800 euros.

monthly_income = 2800
expenses = 1250
remaining_balance = monthly_income - expenses
print(remaining_balance)



# Exercise 13 - Monthly Savings
# A person earns 2800 euros per month.
# Their monthly expenses are:
# Rent: 900 euros
# Food: 350 euros
# Transport: 150 euros
# Subscriptions: 50 euros
#
# Calculate:
# - Total monthly expenses
# - Monthly savings
# - Annual savings
# - Percentage of income saved

monthly_income = 2800
rent = 900
food = 350
transport = 150
subscriptions = 50

total_expenses = rent + food + transport + subscriptions
monthly_savings = monthly_income - total_expenses
annual_savings = monthly_savings * 12
percentage_saved = (monthly_savings / monthly_income) * 100

print("Total monthly expenses:", total_expenses)
print("Monthly savings:", monthly_savings)
print("Annual savings:", annual_savings)
print("Percentage of income saved:", percentage_saved, "%")


# Exercise 14 - Retail Profit
# A shop purchases 150 products at 2.50 euros each.
# Each product is sold for 4.99 euros.
#
# Calculate:
# - Total purchase cost
# - Total sales revenue
# - Total gross profit
# - Profit margin as a percentage of sales revenue

purchase_cost = 150 * 2.50
sales_revenue = 150 * 4.99
gross_profit = sales_revenue - purchase_cost
profit_margin = (gross_profit / sales_revenue) * 100

print("Total purchase cost:", purchase_cost)
print("Total sales revenue:", sales_revenue)
print("Total gross profit:", gross_profit)
print("Profit margin:", profit_margin, "%")


# Exercise 15 - Working Hours
# An employee works 38 hours per week
# and earns 16.50 euros per hour.
#
# Calculate:
# - Weekly gross salary
# - Annual gross salary (52 weeks)
# - Average monthly gross salary
# - Total annual working hours

weekly_gross_salary = 38 * 16.50
annual_gross_salary = weekly_gross_salary * 52
average_monthly_gross_salary = annual_gross_salary / 12
total_annual_working_hours = 38 * 52

print("Weekly gross salary:", weekly_gross_salary)
print("Annual gross salary:", annual_gross_salary)
print("Average monthly gross salary:", average_monthly_gross_salary)
print("Total annual working hours:", total_annual_working_hours)
