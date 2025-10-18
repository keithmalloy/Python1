"""Assignment 15
Challenge: Write the function using recursion.

===================================
Description: Create a function named is_palindrome that takes a string as input
 and returns True if it is a palindrome, and False otherwise."""

# Create the function
def is_palindrome(text):
    # Remove punctuation, spaces, and make everything lowercase
    cleaned_text = ""
    for character in text:
        if character.isalnum():
            cleaned_text += character.lower()

    #  Base case:
    if len(cleaned_text) <= 1:
        return True

    # Recursive step:
    return (cleaned_text[0] == cleaned_text[-1]) and is_palindrome(cleaned_text[1:-1])


#Run function
user_input = input("Enter a string: ")

result = is_palindrome(user_input)
print("Function returned:", result)
