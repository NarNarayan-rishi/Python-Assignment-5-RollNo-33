# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 27
# Description: Write a program to display the current file pointer position using tell().

filename = "tell_demo.txt"
with open(filename, "w") as f:
    f.write("Hello World! Welcome to Python.")

with open(filename, "r") as file:
    print("Initial position (tell):", file.tell())
    file.read(5)
    print("Position after reading 5 bytes (tell):", file.tell())
    file.read(6)
    print("Position after reading 6 more bytes (tell):", file.tell())
