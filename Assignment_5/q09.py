# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 9
# Description: Write a program to display only those lines of a file that contain a particular word.

filename = "sample.txt"
search_word = "Python"

print(f"Lines containing the word '{search_word}':")
with open(filename, "r") as file:
    for line in file:
        if search_word.lower() in line.lower():
            print(line.strip())
