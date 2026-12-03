# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 49
# Description: Write a program to rename a text file and then display its contents.

import os

original_file = "notes_before_rename.txt"
renamed_file = "notes_after_rename.txt"

with open(original_file, "w") as f:
    f.write("Important Python Lab Notes - Student: Dhruv Gupta\n")

if os.path.exists(renamed_file):
    os.remove(renamed_file)

os.rename(original_file, renamed_file)
print(f"Renamed '{original_file}' to '{renamed_file}'.")

print("\nReading contents of renamed file:")
with open(renamed_file, "r") as f:
    print(f.read())
