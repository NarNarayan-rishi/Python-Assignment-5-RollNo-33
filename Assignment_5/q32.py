# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 32
# Description: Write a program to count the number of uppercase and lowercase letters in a file.

filename = "sample.txt"
upper_count = 0
lower_count = 0

with open(filename, "r") as file:
    content = file.read()
    for ch in content:
        if ch.isupper():
            upper_count += 1
        elif ch.islower():
            lower_count += 1

print(f"File '{filename}' statistics:")
print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)
