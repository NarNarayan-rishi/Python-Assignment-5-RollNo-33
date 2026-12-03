# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 15
# Description: Write a program to append additional text to an existing file.

filename = "welcome.txt"

# Opening in append mode 'a'
with open(filename, "a") as file:
    file.write("Appended line: Learning Python step by step.\n")

print(f"Appended additional text to '{filename}'.")

with open(filename, "r") as file:
    print("\nUpdated contents:")
    print(file.read())
