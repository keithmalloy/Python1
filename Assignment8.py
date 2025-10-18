"""Assignment 8
Challenge: Implement error handling to ensure that the user enters valid marks (between 0 and 100) for each subject.

=================================================
Input: Ask the user to enter their marks for three subjects.
Processing: Calculate the average of the marks. Determine the grade based on the average:
90 and above: A
80-89: B
70-79: C
60-69: D
Below 60: F
Output: Display the calculated grade."""

#Input: Ask the user to enter their marks for three subjects.
score1 = int(input('please enter the first score: '))
score2 = int(input('please enter the second score: '))
score3 = int(input('please enter the third score: '))

# Implement error handling to ensure that the user enters valid marks (between 0 and 100) for each subject

if (0 <= score1 <= 100) and (0 <= score2 <= 100) and (0 <= score3 <= 100):

    #Processing: Calculate the average of the marks. Determine the grade based on the average:
    score = (score1 + score2 + score3) / 3

    if score >= 90:
        print('a')
    elif score >= 80:
        print('b')
    elif score >= 70:
        print('c')
    elif score >= 60:
        print('d')
    else:
        print('F')

else:
    print("Error: All scores must be between 0 and 100.")

