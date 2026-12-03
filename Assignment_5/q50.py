# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 50
# Description: Write a program to create a text file, write data into it, read its contents, close it and finally delete it.

import os

filename = "lifecycle_test.txt"

# 1. Create and write
print("1. Creating and writing to file...")
file = open(filename, "w")
file.write("Temporary lifecycle test file for Dhruv Gupta.\nCSE B.Tech 2nd Year.\n")
file.close()

# 2. Read contents
print("2. Reading contents from file...")
file = open(filename, "r")
print("--- Content ---")
print(file.read().strip())
print("---------------")

# 3. Close file
print("3. Closing file...")
file.close()
print("Is file closed?:", file.closed)

# 4. Delete file
print("4. Deleting file...")
os.remove(filename)
print("File deleted successfully. Exists?:", os.path.exists(filename))
