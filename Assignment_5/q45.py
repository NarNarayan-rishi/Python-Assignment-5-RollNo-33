# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 45
# Description: Write a program to create a new directory using the os module.

import os

dir_name = "demo_folder"

if not os.path.exists(dir_name):
    os.mkdir(dir_name)
    print(f"Directory '{dir_name}' created successfully using os.mkdir().")
else:
    print(f"Directory '{dir_name}' already exists.")
