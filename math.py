import math

math1 = abs(2 - 3)
math2 = abs(2) + abs(-3)
print(math1)
print(math2)

x = input("x: ")
y = int(x) + 1
print(f"x: {x}, y: {y}")


Temperature = int(input())
if Temperature > 35:
    print("it's warm. Drink water")
elif Temperature > 20:
    print("Its a nice weather")
else:
    print("its cold")
print("Done")


age = 22

if age >= 18:
    print("eligible")
else:
    print("Not eligible")