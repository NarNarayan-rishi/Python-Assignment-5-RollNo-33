# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 3
# Description: Write a program to read only the first 10 characters from a file.

filename = "char_demo.txt"
with open(filename, "w") as f:
    f.write("Antigravity Python Lab for Dhruv Gupta")

with open(filename, "r") as file:
    # Passing number of bytes/characters to read()
    first_10 = file.read(10)
    print("First 10 characters from file:")
    print(f"'{first_10}'")
