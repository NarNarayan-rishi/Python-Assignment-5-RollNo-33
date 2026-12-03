# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 41
# Description: Write a program to check whether a specified file exists using standard file-related functions.

import os

filename = "sample.txt"

if os.path.exists(filename):
    print(f"The file '{filename}' EXISTS.")
else:
    print(f"The file '{filename}' DOES NOT exist.")
