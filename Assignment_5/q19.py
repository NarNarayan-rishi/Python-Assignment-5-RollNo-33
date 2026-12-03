# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 19
# Description: Write a program to store the multiplication table of a given number in a text file.

num = int(input("Enter number for multiplication table: "))
filename = f"table_of_{num}.txt"

with open(filename, "w") as f:
    f.write(f"Multiplication Table of {num}:\n")
    for i in range(1, 11):
        f.write(f"{num} x {i:2d} = {num * i}\n")

print(f"Table of {num} saved to '{filename}'.")
with open(filename, "r") as f:
    print(f.read())
