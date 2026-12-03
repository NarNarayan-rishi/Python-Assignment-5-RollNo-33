# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 28
# Description: Write a program to change the file pointer position using seek().

filename = "seek_demo.txt"
with open(filename, "w") as f:
    f.write("0123456789ABCDEF")

with open(filename, "r") as file:
    print("Pointer initially at:", file.tell())
    file.seek(10)  # Move pointer to byte index 10
    print("Pointer after seek(10):", file.tell())
    data = file.read(6)
    print("Data read from index 10:", data)
