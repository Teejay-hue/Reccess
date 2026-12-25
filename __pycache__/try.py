high_income = False
good_credit = True
student = False
successful =  False

if high_income or good_credit or not student:
    print("Eligible")
else:
    print("Not Eligible")

age = 45
if 18>= age < 65:
    print("Eligible")

for number in range(1, 10, 2):
    print("Attempt", number , number * ".")

for number in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break
else: 
    print("Attemepted 3 times and failed")


for x in range(5):
    for y in range(3):
        print(f"({x}, {y})")

for x in "hello":
    print(x)


    
