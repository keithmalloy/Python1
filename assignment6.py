"""Assignment 6
Challenge: Allow the user to choose from multiple currency pairs and implement appropriate error handling for invalid currency inputs.

==============================================
Input: Ask the user to enter an amount in one currency (e.g., USD).
Processing: Convert the amount to another currency (e.g., EUR) using a fixed exchange rate.
Output: Display the converted amount in the target currency.
"""

# Input Ask the user to enter an amount in one currency
usd_amount = float(input("Enter amount in USD: "))

# Show conversion pair options
print("Choose a currency to convert to: YEN, EURO, or POUND")

# Ask for converted currency name
currency = input("Enter the name of the currency: ").upper()

# Processing and Output
if currency == "YEN":
    converted_amount = usd_amount * 152.46
    print("Amount in YEN:", converted_amount)

elif currency == "EURO":
    converted_amount = usd_amount * 0.92
    print("Amount in EUROS:", converted_amount)

elif currency == "POUND":
    converted_amount = usd_amount * 0.81
    print("Amount in POUNDS:", converted_amount)

# Error handling if unavailable currency pair
else:
    print("Invalid currency name entered.")