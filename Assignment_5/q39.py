# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 39
# Description: Write a program to read a file and write its contents into another file in reverse character order.

source_file = "sample.txt"
reversed_file = "reversed_sample.txt"

with open(source_file, "r") as src:
    content = src.read()

reversed_content = content[::-1]

with open(reversed_file, "w") as out:
    out.write(reversed_content)

print(f"Wrote reversed character contents into '{reversed_file}'.")
