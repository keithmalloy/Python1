"""Assignment 10
Challenge: Implement error handling to ensure that the user enters a positive integer for the age.

==================================
Input: Prompt the user to enter their age.
Processing: Classify the age into different categories:
Under 18: Minor
18-65: Adult
Above 65: Senior citizen
Output: Display the category based on the entered age."""

#Input Prompt the user to enter their age.

age_input = int(input("Enter your age: "))

# Check input is number. not empty or string

if age_input.isdigit():