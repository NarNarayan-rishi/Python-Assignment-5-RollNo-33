# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 43
# Description: Write a program to rename an existing file using the os module.

import os

old_name = "test_rename_old.txt"
new_name = "test_rename_new.txt"

# Create file to rename
with open(old_name, "w") as f:
    f.write("File to test os.rename()")

if os.path.exists(new_name):
    os.remove(new_name)

os.rename(old_name, new_name)
print(f"Successfully renamed '{old_name}' to '{new_name}'.")
