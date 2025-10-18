'''
Challenge: Implement error handling to ensure that the user enters a non-negative number for the time duration.



=======================================================

Input: Prompt the user to enter a time duration in hours.

Processing: Convert the time duration to minutes and seconds.

Output: Display the converted time duration in minutes and seconds.'''


#input

# Input: Prompt the user to enter a time duration in hours.
hours = float(input("Enter time duration in hours: "))

#make sure time duration is positive
if hours < 0:
    print("Sorry, the time duration cannot be negative.")


#Processing: Convert the time duration to minutes and seconds.
else:
    total_seconds = hours * 3600
    minutes = int(total_seconds / 60)
    seconds = int(total_seconds - (minutes * 60))

# Output: Display the converted time duration in minutes and seconds
    print(f"{hours} hours is equal to {minutes} minutes and {seconds} seconds.")
