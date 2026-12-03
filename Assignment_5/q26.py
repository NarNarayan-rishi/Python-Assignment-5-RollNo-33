# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 26
# Description: Write a program to demonstrate opening a file in append and read mode (a+).

filename = "aplus_demo.txt"

# 'a+' opens for reading and appending (pointer at end for writes)
with open(filename, "a+") as file:
    file.write("New entry appended in a+ mode.\n")
    file.seek(0)  # Rewind to read from start
    content = file.read()
    print("Content read in a+ mode:")
    print(content)
