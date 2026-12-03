# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 33
# Description: Write a program to count the number of digits and special characters in a text file.

filename = "sample.txt"
digit_count = 0
special_count = 0

with open(filename, "r") as file:
    content = file.read()
    for ch in content:
        if ch.isdigit():
            digit_count += 1
        elif not ch.isalnum() and not ch.isspace():
            special_count += 1

print(f"Digits in file: {digit_count}")
print(f"Special characters in file: {special_count}")
