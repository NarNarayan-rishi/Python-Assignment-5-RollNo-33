# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 2
# Description: Write a program to read the entire contents of a file using the read() function.

filename = "data_demo.txt"
with open(filename, "w") as f:
    f.write("Python is an interpreted, high-level programming language.\nIt was created by Guido van Rossum.\n")

# Reading entire content at once using read()
file = open(filename, "r")
full_text = file.read()
print("--- File Contents (using read()) ---")
print(full_text)
file.close()
