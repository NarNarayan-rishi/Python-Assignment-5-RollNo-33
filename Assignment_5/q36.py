# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 36
# Description: Write a program to find the longest word in a text file.

filename = "sample.txt"

with open(filename, "r") as file:
    words = file.read().split()

if words:
    longest = ""
    for w in words:
        cleaned_word = w.strip(".,!?:;\"'")
        if len(cleaned_word) > len(longest):
            longest = cleaned_word
    print(f"The longest word in '{filename}' is '{longest}' (length: {len(longest)}).")
else:
    print("The file is empty.")
