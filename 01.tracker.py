# Name: [jatin kumar]
# Date: [19-oct-2025]
# Project: Daily Calorie Tracker
# Description:
# This program helps users record their daily meals and calorie intake.
# It calculates the total and average calories consumed and compares
# the total intake with the user's daily calorie limit.

# -------------------------------------------------------------
# Task 1: Setup & Introduction
# -------------------------------------------------------------

print("========================================")
print("        Daily Calorie Tracker           ")
print("========================================")
print("Welcome! This program helps you track your daily calorie intake.")
print("You can enter your meals and their calorie values, and the program")
print("will calculate your total and average intake and check whether")
print("you stayed within your daily calorie limit.\n")

# -------------------------------------------------------------
# Task 2: Input & Data Collection
# -------------------------------------------------------------

meal_names = []       # List to store meal names
meal_calories = []    # List to store calorie amounts

# Ask how many meals the user wants to enter
num_meals = int(input("How many meals would you like to enter today? "))

# Collect meal information using a loop
for i in range(num_meals):
    print(f"\nMeal {i + 1}:")
    meal = input("Enter meal name (e.g., Breakfast, Lunch, Snack): ")
    calories = float(input("Enter calorie amount: "))
    
    meal_names.append(meal)
    meal_calories.append(calories)

# -------------------------------------------------------------
# Task 3: Calorie Calculations
# -------------------------------------------------------------

# Calculate total and average calorie intake
total_calories = sum(meal_calories)
average_calories = total_calories / len(meal_calories)

# Ask user for daily calorie limit
daily_limit = float(input("\nEnter your daily calorie limit: "))

# -------------------------------------------------------------
# Task 4: Exceed Limit Warning System
# -------------------------------------------------------------

if total_calories > daily_limit:
    print("\nYou have exceeded your daily calorie limit.")
    print(f"Total consumed: {total_calories:.2f} kcal | Limit: {daily_limit:.2f} kcal")
    print("Try to eat lighter meals tomorrow to stay within your goal.")
else:
    print("\nGood job! You are within your daily calorie goal.")
    print(f"Total consumed: {total_calories:.2f} kcal | Limit: {daily_limit:.2f} kcal")

# -------------------------------------------------------------
# Task 5: Neatly Formatted Output
# -------------------------------------------------------------

print("\n========================================")
print("           DAILY CALORIE SUMMARY        ")
print("========================================")
print(f"{'Meal Name':<15}{'Calories':>10}")
print("----------------------------------------")

# Display each meal and its calories
for meal, cal in zip(meal_names, meal_calories):
    print(f"{meal:<15}{cal:>10.2f}")

print("----------------------------------------")
print(f"{'Total:':<15}{total_calories:>10.2f}")
print(f"{'Average:':<15}{average_calories:>10.2f}")
print("========================================")

print("\nThank you for using the Daily Calorie Tracker.")