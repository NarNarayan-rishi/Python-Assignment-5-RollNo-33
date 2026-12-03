# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 38
# Description: Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

source_file = "sample.txt"
output_file = "uppercase_sample.txt"

with open(source_file, "r") as src, open(output_file, "w") as out:
    content = src.read()
    out.write(content.upper())

print(f"Converted contents of '{source_file}' to uppercase in '{output_file}'.")
with open(output_file, "r") as f:
    print(f.read())
