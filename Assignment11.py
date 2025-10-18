'''Challenge: Use a loop structure to generate the Collatz sequence until it reaches 1. Handle cases where the user enters a non-numeric input.

=================================
Description: Write a program that generates the Collatz sequence for a given positive integer entered by the user. The Collatz sequence is generated iteratively by repeatedly applying the following rules:
If the current number is even, divide it by 2.
If the current number is odd, multiply it by 3 and add 1.
'''

print ("please enter a positive integer")
user_input = input()

#validate input and repeat until user enters a number
while not user_input.isdigit() or int(user_input) <= 0:
    print("Invalid input, please enter a positive number")
    user_input = input("enter the number here: ")

#convert input into a number

number = int(user_input)

print("collatz sequence for ", number)

#generate loop that will run until it becomes 1
while number != 1:
    print(number, end=" -> ")
    if number % 2 == 0: #if the number is even divide by 2
        number = number // 2
    else:
        #number is odd do following
        number = number * 3 + 1

    print(number)
