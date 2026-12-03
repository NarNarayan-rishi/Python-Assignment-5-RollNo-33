# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 37
# Description: Write a program to read a file and display only those lines that start with a particular character.

filename = "sample.txt"
prefix_char = "W"

print(f"Lines starting with '{prefix_char}':")
with open(filename, "r") as file:
    for line in file:
        if line.startswith(prefix_char):
            print(line.strip())
