# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 34
# Description: Write a program to count the occurrences of a particular word in a text file.

filename = "sample.txt"
target_word = "Python"

with open(filename, "r") as file:
    content = file.read()
    words = content.split()
    count = 0
    for w in words:
        if w.strip(".,!?:;").lower() == target_word.lower():
            count += 1

print(f"The word '{target_word}' occurs {count} time(s) in '{filename}'.")
