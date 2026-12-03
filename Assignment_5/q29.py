# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 29
# Description: Write a program to read a file from a specified file pointer position.

filename = "seek_demo.txt"
target_position = 5

with open(filename, "r") as file:
    file.seek(target_position)
    print(f"File pointer set to position {target_position}.")
    remaining_text = file.read()
    print("Remaining text read:", remaining_text)
