# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 10
# Description: Write a program to display the contents of a file in reverse order of lines.

filename = "sample.txt"

with open(filename, "r") as file:
    lines = file.readlines()

print("File contents in reverse order of lines:")
for line in reversed(lines):
    print(line.strip())
