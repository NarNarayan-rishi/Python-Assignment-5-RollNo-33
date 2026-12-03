# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 17
# Description: Write a program to copy the contents of one text file into another file.

source_file = "source.txt"
dest_file = "destination.txt"

# Create sample source file
with open(source_file, "w") as f:
    f.write("This content is copied from source to destination.\nPython file handling makes copying easy.\n")

# Reading from source and writing to destination
with open(source_file, "r") as src, open(dest_file, "w") as dest:
    content = src.read()
    dest.write(content)

print(f"Successfully copied contents from '{source_file}' to '{dest_file}'.")
