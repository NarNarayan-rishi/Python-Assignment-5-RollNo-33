# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 20
# Description: Write a program to store the first 100 natural numbers in a text file.

filename = "numbers_1_to_100.txt"

with open(filename, "w") as f:
    for i in range(1, 101):
        f.write(str(i) + "\n")

print(f"Stored numbers 1 to 100 in '{filename}'.")
