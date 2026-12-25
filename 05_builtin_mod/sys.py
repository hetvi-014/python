import sys
import math
import random

print(sys.version)
print(sys.platform)
print(sys.path)
print(sys.argv)


if len(sys.argv) > 1:
    print("Username:", sys.argv[1])
else:
    print("No username provided")


print(math.sqrt(64))
print(math.factorial(5))
print(math.ceil(4.2))
print(math.floor(4.8))
print(math.pi)


print(random.randint(1, 10))
print(random.choice(["Admin", "User", "Guest"]))

