"""Challenge: Implement error handling to ensure that the length and width entered by the user are positive numbers.



=================================

Input: Ask the user to enter the length and width of a rectangle.

Processing: Calculate the area of the rectangle using the formula: Area = Length * Width.

Output: Display the calculated area of the rectangle."""

# Input: Ask the user to enter the length and width of a rectangle.
length = int(input("Enter the length: "))
width = int(input("Enter the width: "))

# Check if the number is negative
if length < 0:
    print("Sorry, the length is negative.")

    if width < 0:
        print("Sorry, the width is negative.")

else:
    # Processing: Calculate the area of the rectangle using the formula: Area = Length * Width.
    area = length * width


    # Output: Display the calculated area of the rectangle.
    print(f" the area of the rectangle is: {area}.")