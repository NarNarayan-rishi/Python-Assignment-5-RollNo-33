# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 4
# Description: Write a program to read a file line by line using the readline() function.

filename = "lines_demo.txt"
with open(filename, "w") as f:
    f.write("Line 1: Python Basics\nLine 2: Data Structures\nLine 3: File Handling\n")

file = open(filename, "r")
print("Reading file line-by-line using readline():")

line = file.readline()
line_number = 1
while line != "":
    print(f"{line_number}: {line.strip()}")
    line = file.readline()
    line_number += 1

file.close()
