import random

print(random.random())


names = ["hetvi","rahul","priyanka","sneha"]

print(random.choice(names))

random.shuffle(names)
print(names)