"""
Personal Introduction Program
Author: Paras Ahuja
Description: A simple Python program that collects a user's name, age,
             and hobby, then displays a friendly, personalized welcome
             message using f-strings.

Week 1 - Python Basics Internship Task
"""

# ------------------------------------------------------------
# STEP 1: Collect user information using input()
# ------------------------------------------------------------
name = input("What is your name? ")
age = input("How old are you? ")
hobby = input("What is your favorite hobby? ")

# ------------------------------------------------------------
# STEP 2: Convert age to a number so it can be used in calculations
# ------------------------------------------------------------
age = int(age)

# ------------------------------------------------------------
# STEP 3: Display the personalized welcome message
# ------------------------------------------------------------
print(f"\n🎉 Welcome {name}! 🎉")
print(f"You are {age} years old and you love {hobby}.")