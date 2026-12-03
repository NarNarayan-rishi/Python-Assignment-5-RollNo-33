# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 44
# Description: Write a program to delete an existing file using the os module.

import os

file_to_delete = "temp_delete_me.txt"

# Create a temporary file
with open(file_to_delete, "w") as f:
    f.write("Temporary file for deletion test.")

print(f"File '{file_to_delete}' exists before deletion:", os.path.exists(file_to_delete))

os.remove(file_to_delete)
print(f"File '{file_to_delete}' deleted using os.remove().")
print("Exists after deletion:", os.path.exists(file_to_delete))
