# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 31
# Description: Write a program to count the number of vowels in a text file.

filename = "sample.txt"
vowels = "aeiouAEIOU"
count = 0

with open(filename, "r") as file:
    content = file.read()
    for ch in content:
        if ch in vowels:
            count += 1

print(f"Total vowels in '{filename}': {count}")
