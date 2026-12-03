# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 25
# Description: Write a program to demonstrate opening a file in write and read mode (w+).

filename = "wplus_demo.txt"

# 'w+' truncates file and opens for writing and reading
with open(filename, "w+") as file:
    file.write("Hello from w+ mode!")
    file.seek(0)  # Move pointer back to start to read
    content = file.read()
    print("Content read after writing in w+ mode:", content)
