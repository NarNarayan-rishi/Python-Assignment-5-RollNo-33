# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 11
# Description: Write a program to create a new text file and write a welcome message into it.

filename = "welcome.txt"

with open(filename, "w") as file:
    file.write("Welcome to Python File Handling Assignment!\n")
    file.write("Created by: Dhruv Gupta (Roll No: 25000101033)\n")

print(f"Successfully created '{filename}' and wrote welcome message.")

# Verifying by reading back
with open(filename, "r") as file:
    print("\nContents of created file:")
    print(file.read())
