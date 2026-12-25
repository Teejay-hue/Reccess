# while True:
#   command = input(">>")
#  print("ECHO", command)
# if command.lower() == "quit":
#    break
range(1, 10)

count = 0
for number in range(2, 100, 2):
    print(number, number * ".")
    count += 1
print(f"you have {count} even numbers")

# reccess = int("long")
# for x in "hello":
#   print(x)
#  reccess += 1
# print("you have {reccess} letters")


count = 0
for number in range(1, 10):
    if number % 2 == 0:
        print(number)
        count += 1
print(f"you have {count} even numbers")


def type_react(first_name, last_name):
    print(f"Hi {first_name} {last_name}")
    print("Welcome aboard")


type_react("Alaka", "Wisdom")


def get_greeting(name):
    return f"Hi {name}"

message = get_greeting("teejay")
print(message.title())
file = open("content.txt", "w")
file.write(message)

def increment(number, by):
    return number + by

result = increment(2, -1)
print(result)

print(increment(2, 1))

print("55")