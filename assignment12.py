"""Challenge: Use nested loop structures to print the pattern efficiently and neatly.
Allow the user to specify the character used for the pattern.

=========================================
Description: Develop a program that prompts the user to enter the number of rows for a pattern
 and then prints a pattern of asterisks (*) in the form of a right triangle.
"""
# Input number of rows and character for pattern

rows = int(input("Enter the number of rows: "))
character = input("Enter the character to be used: ")

# Outer loop numbers rows
current_row = 1
while current_row <= rows:
    # Inner loop: print characters in the current row
    printed_characters = 0
    while printed_characters < current_row:
        print(character, end="")
        printed_characters += 1
    print()
    current_row += 1