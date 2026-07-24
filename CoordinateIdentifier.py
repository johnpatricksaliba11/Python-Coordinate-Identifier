print("Python Coordinate Identifier")

#Assigning inputs
x = int(input("\nPlease enter the X coordinate: "))
y = int(input("\nPlease enter the Y coordinate: "))

#Declaring conditions
if x == 0 and y == 0:
    print("\nThe X and Y coordinate is at origin.")
elif x > 0 and y > 0:
    print("\nThe X and Y coordinate is at Quadrant 1.")
elif x < 0 and y < 0:
    print("\nThe X and Y coordinate is at Quadrant 3.")
elif x < 0 and y > 0: 
    print("\nThe X and Y coordinate is at Quadrant 2.")
elif x > 0 and y < 0:
    print("\nThe X and Y coordinate is at Quadrant 4.")