# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 42
# Description: Write a program to display the name and other available information of a file using appropriate file-related functions.

import os

filename = "sample.txt"
file = open(filename, "r")

print("File Information:")
print("  Name         :", file.name)
print("  Mode         :", file.mode)
print("  Is Closed?   :", file.closed)
print("  Encoding     :", file.encoding)
file.close()

print("  Size (bytes) :", os.path.getsize(filename))
print("  Is File?     :", os.path.isfile(filename))
