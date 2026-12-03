# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 21
# Description: Write a program to demonstrate opening a file in read mode (r).

filename = "read_mode_demo.txt"
with open(filename, "w") as f:
    f.write("Demonstrating 'r' mode: file is opened for reading only.\n")

file = open(filename, "r")
content = file.read()
print("File content read in 'r' mode:")
print(content)
file.close()
