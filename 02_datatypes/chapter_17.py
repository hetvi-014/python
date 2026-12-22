def greet(name):
    print(f"Hello, {name}!")

greet("hetvi")

def student(name, age):
    print(name)
    print(age)

student("Hetvi", 24)

def add_numbers(*args):
    print(args)

add_numbers(1, 2, 3, 4, 5)

def add_numbers(*args):
    total = 0

    for number in args:
        total += number

    return total

print(add_numbers(10, 20, 30))
print(add_numbers(5, 10, 15, 20, 25))