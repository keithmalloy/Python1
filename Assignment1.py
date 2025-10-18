'''
Challenge: Handle cases where the user enters non-numeric input for the principal amount, interest rate, or time period, and provide appropriate error messages.



=============================

Input: Prompt the user to enter the principal amount, interest rate (in percentage), and the time period (in years).

Processing: Calculate the simple interest using the formula: Simple Interest = (Principal * Rate * Time) / 100.

Output: Display the calculated simple interest.
'''

#Input section

principal = float(input('Enter principal amount: '))
rate = float(input('Enter interest rate (in %): '))
time = float(input('Enter time period (in years): '))

#processing Simple Interest = (Principal * Rate * Time) / 100
simple_interest = principal * rate * time / 100

#output Display the calculated simple interest.
print('the calculated simple interest is:', simple_interest)
