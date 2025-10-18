"""Assignment 13
Challenge: Use a loop structure to compare characters from both
 ends of the string to determine whether it is a palindrome.

===================================
Description: Write a program that prompts the user
 to enter a string and then checks whether it is a palindrome.
A palindrome is a word, phrase, number, or other sequence of
characters that reads the same forward and backward."""


# Prompt the user to enter a string
user_input = input("Enter a string: ")

# Remove punctuation, spaces, and make everything lowercase
cleaned_input = ""
for character in user_input:
    if character.isalnum():
        cleaned_input += character.lower()

# Get the length of the cleaned string
length = len(cleaned_input)


# Loop to compare characters from both ends
for index in range(length):
    if cleaned_input[index] == cleaned_input[length - 1 - index]:
        is_palindrome = True
    else:
        is_palindrome = False
        break

# Output the result
if is_palindrome:
    print("The string is a palindrome!")
else:
    print("The string is not a palindrome.")