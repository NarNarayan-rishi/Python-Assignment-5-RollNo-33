# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 7
# Description: Write a program to count the total number of lines in a text file.

filename = "sample.txt"
with open(filename, "r") as file:
    lines = file.readlines()
    total_lines = len(lines)

print(f"Total number of lines in '{filename}': {total_lines}")
