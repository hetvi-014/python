#global keywords

count = 10

def update():
    global count
    count = 20

#here we are calling fucntion and this will update count=10 to count=20
update()
print(count)