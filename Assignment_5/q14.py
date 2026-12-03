# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 14
# Description: Write a program to accept text from the user and store it in a file.

filename = "user_input.txt"

user_text = input("Enter text to save in file: ")

with open(filename, "w") as file:
    file.write(user_text + "\n")

print(f"User text successfully saved to '{filename}'.")
