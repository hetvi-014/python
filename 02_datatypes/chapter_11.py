#strings and methods for strings

name = "Python"
print(type(name))
print(name[0])
print(name[1])
print(name[3])
print(name[5])
print(name.upper())
print(name.title())
print(name.swapcase())
print(name.strip())
print(name.lstrip())
print(name.rstrip())

message = "I am learning Python"
print(message.find("Python"))
print(message.replace("Python", "Java"))
print(message.count("n"))
print(message.startswith("I"))

#name[0] = "u" rasing an error because strings are immutable