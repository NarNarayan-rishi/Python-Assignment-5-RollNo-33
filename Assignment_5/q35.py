# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 35
# Description: Write a program to search for a specific word in a file and display whether it exists.

filename = "sample.txt"
search_word = input("Enter word to search in file: ")

found = False
with open(filename, "r") as file:
    for line in file:
        if search_word.lower() in line.lower():
            found = True
            break

if found:
    print(f"Result: The word '{search_word}' EXISTS in '{filename}'.")
else:
    print(f"Result: The word '{search_word}' was NOT FOUND in '{filename}'.")
