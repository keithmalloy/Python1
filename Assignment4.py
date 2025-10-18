'''Challenge: Implement error handling to ensure that the user enters numeric values for the coordinates.



============================================

Input: Prompt the user to enter the coordinates of two points in a 2D plane (x1, y1) and (x2, y2).

Processing: Calculate the distance between the two points using the distance formula: Distance = sqrt((x2 - x1)^2 + (y2 - y1)^2).

Output: Display the calculated distance between the two points.
'''

#input
x1 = float(input("Enter a point x1: "))
x2 = float(input("Enter a point x2: "))
y1 = float(input("Enter a point y1: "))
y2 = float(input("Enter a point y2: "))

#processing
dx_squared = (x2 - x1) ** 2
dy_squared = (y2 - y1) ** 2
distance_squared = dx_squared + dy_squared
distance = distance_squared ** .5

#output
print("The distance between the two points is: ", distance)