# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 46
# Description: Write a program to display all filenames present in a specified directory.

import os

path = "."
print(f"Listing files and folders in directory '{path}':")

items = os.listdir(path)
for item in sorted(items):
    print(" -", item)
