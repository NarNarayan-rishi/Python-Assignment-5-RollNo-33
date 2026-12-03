# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 6
# Description: Write a program to count the total number of characters in a text file.

filename = "sample.txt"
with open(filename, "r") as file:
    content = file.read()
    total_characters = len(content)

print(f"Total number of characters in '{filename}': {total_characters}")
