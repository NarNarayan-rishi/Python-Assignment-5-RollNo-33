# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 47
# Description: Write a program to check whether a specified path represents a file or directory.

import os

target_path = "sample.txt"

if os.path.exists(target_path):
    if os.path.isfile(target_path):
        print(f"'{target_path}' is a regular FILE.")
    elif os.path.isdir(target_path):
        print(f"'{target_path}' is a DIRECTORY.")
else:
    print(f"'{target_path}' does not exist.")
