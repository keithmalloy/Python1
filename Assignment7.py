"""Assignment 7
Challenge: Handle cases where the user enters non-numeric input for the year and provide appropriate error messages.

===============================================
Input: Prompt the user to enter a year.
Processing: Determine whether the entered year is a leap year or not. A leap year is divisible by 4 but not by 100 unless it is also divisible by 400.
Output: Display whether the entered year is a leap year or not."""

# Input: Prompt the user to enter a year.
input_year = input("Enter a year: ")

# Handle cases where the user enters non-numeric input for the year
if input_year.isdigit():
    year = int(input_year)


#Processing: Determine whether the entered year is a leap year or not. A leap year is divisible by 4 but not by 100 unless it is also divisible by 400.

    if (year % 4 == 0) or (year % 100 == 0 and year % 400 == 0):

        #Output: Display whether the entered year is a leap year or not
     print(f"{year} is a leap year.")

    else:
        print(f"{year} is not a leap year.")


# provide appropriate error message
else:
        print("Error: Not a valid numeric year.")