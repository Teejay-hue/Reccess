import math

# print("To get the Average of 2 Integers \n Enter your First integer: ")
# integer_1 = int(input())
# print("Enter your Second integer: ")
# integer_2 = int(input())

# average = (integer_1 + integer_2) / 2

# print(average)

# Calculating area of a circle
print("I can calculate the area of a circle 😀")
pi_of_a_circle = math.pi
radius_input = input(
    "If you do not have a raduis but a DIAMETER press enter \n Enter your specified radius to get the Area_Of_A_Circle:").strip
if radius_input != "":
    radius = float(radius_input)

else:
    diameter_input = int(input(
        "Enter your specified diameter to get the radius used to Calculate Area_Of_A_Circle:").strip)
    radius = float(diameter_input) / 2


Area_of_the_circle = pi_of_a_circle * (radius ** 2)
print(f"Area: {Area_of_the_circle:.2f}")
