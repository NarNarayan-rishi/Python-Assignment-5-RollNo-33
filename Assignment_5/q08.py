# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 8
# Description: Write a program to count the total number of words in a text file.

filename = "sample.txt"
with open(filename, "r") as file:
    content = file.read()
    words = content.split()
    total_words = len(words)

print(f"Total number of words in '{filename}': {total_words}")
