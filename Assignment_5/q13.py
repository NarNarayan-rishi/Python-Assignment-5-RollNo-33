# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 13
# Description: Write a program to write multiple lines into a file using the writelines() function.

filename = "writelines_demo.txt"
lines = [
    "Python is versatile.\n",
    "It is widely used in AI, Data Science, and Web Development.\n",
    "It has clean and readable syntax.\n"
]

with open(filename, "w") as file:
    file.writelines(lines)

print(f"Successfully wrote lines using writelines() to '{filename}'.")
