# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 48
# Description: Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os

filename = "sample.txt"

exists = os.path.exists(filename)
print(f"os.path.exists('{filename}') : {exists}")

if exists:
    size = os.path.getsize(filename)
    print(f"os.path.getsize('{filename}'): {size} bytes")
