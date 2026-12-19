numbers = []

for i in range (0,6):
    numbers.append(i)

print(numbers)

squares = [1,2,3,4,5]
n = [x**2 for x in squares]

print(n)

ns = [1,2,3,4,5,6]

even=[]

for x in ns:
    if x % 2 == 0:
        even.append(x)

print(even)