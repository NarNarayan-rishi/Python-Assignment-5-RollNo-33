# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 24
# Description: Write a program to demonstrate opening a file in read and write mode (r+).

filename = "rplus_demo.txt"
with open(filename, "w") as f:
    f.write("ABCDEFGHIJ")

# 'r+' opens file for both reading and writing (pointer starts at beginning)
with open(filename, "r+") as file:
    old_data = file.read()
    print("Old data:", old_data)
    file.seek(0)
    file.write("12345")

with open(filename, "r") as f:
    print("Data after writing in r+ mode:", f.read())
