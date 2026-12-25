import os

file = "suspicious.exe"

if os.path.exists(file):
    print("File found. Ready for analysis.")
else:
    print("File not found.")
    