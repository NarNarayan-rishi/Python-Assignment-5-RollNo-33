# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 30
# Description: Write a program to demonstrate the use of close() and check whether a file is closed.

filename = "close_demo.txt"

file = open(filename, "w")
file.write("Testing file.close() method.\n")

print("Is file closed before calling close()?:", file.closed)
file.close()
print("Is file closed after calling close() ?:", file.closed)
