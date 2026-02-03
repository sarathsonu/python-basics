"""
PYTHON BASICS: FILE HANDLING
This file contains code examples for file handling concepts.
"""

# ============================================================================
# READING FILES - BASIC WAY
# ============================================================================

# NOT RECOMMENDED - Manual close needed
# file = open("test.txt", "r")
# content = file.read()
# file.close()


# ============================================================================
# READING FILES - WITH CONTEXT MANAGER (RECOMMENDED)
# ============================================================================

# Read entire file as string
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)


# ============================================================================
# READING FILES - READLINES METHOD
# ============================================================================

# Read all lines as list
with open("sample.txt", "r") as file:
    lines = file.readlines()
    for i, line in enumerate(lines, 1):
        print(f"Line {i}: {line}", end="")


# ============================================================================
# READING FILES - READLINE METHOD
# ============================================================================

# Read one line at a time
with open("sample.txt", "r") as file:
    line1 = file.readline()    # First line
    line2 = file.readline()    # Second line
    print(line1)
    print(line2)


# ============================================================================
# ITERATING OVER FILE LINES
# ============================================================================

# Most efficient way to read large files
with open("sample.txt", "r") as file:
    for line in file:
        print(line, end="")  # line already includes newline


# ============================================================================
# WRITING FILES - OVERWRITE MODE
# ============================================================================

# Creates new file or overwrites existing
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is the first line.\n")
    file.write("This is the second line.\n")


# ============================================================================
# WRITING FILES - APPEND MODE
# ============================================================================

# Appends to existing file without overwriting
with open("output.txt", "a") as file:
    file.write("This line is appended.\n")
    file.write("Another appended line.\n")


# ============================================================================
# WRITING MULTIPLE LINES
# ============================================================================

lines = ["Line 1\n", "Line 2\n", "Line 3\n"]

with open("output.txt", "w") as file:
    file.writelines(lines)


# ============================================================================
# WRITING WITH F-STRINGS
# ============================================================================

name = "John"
age = 25
city = "New York"

with open("output.txt", "w") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")
    file.write(f"City: {city}\n")


# ============================================================================
# WRITING DIFFERENT DATA TYPES
# ============================================================================

data = {
    "name": "John",
    "age": 25,
    "hobbies": ["reading", "coding", "gaming"]
}

with open("output.txt", "w") as file:
    for key, value in data.items():
        file.write(f"{key}: {value}\n")


# ============================================================================
# CHECKING IF FILE EXISTS
# ============================================================================

import os

filename = "sample.txt"
if os.path.exists(filename):
    print(f"{filename} exists")
else:
    print(f"{filename} does not exist")


# ============================================================================
# READING AND WRITING WITH ERROR HANDLING
# ============================================================================

try:
    with open("sample.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")
except IOError:
    print("Error reading file!")


# ============================================================================
# FILE MODES
# ============================================================================

# "r"   : Read (default) - file must exist
# "w"   : Write - creates new or overwrites
# "a"   : Append - adds to end of file
# "r+"  : Read and write
# "w+"  : Write and read (truncates file)
# "a+"  : Append and read
# "rb"  : Read binary
# "wb"  : Write binary


# ============================================================================
# SEEKING IN FILES
# ============================================================================

with open("output.txt", "r+") as file:
    # Read first 5 characters
    first_five = file.read(5)
    print(f"First 5 chars: {first_five}")
    
    # Move to beginning
    file.seek(0)
    
    # Read again from beginning
    again = file.read(5)
    print(f"Read again: {again}")


# ============================================================================
# FILE PROPERTIES
# ============================================================================

with open("output.txt", "r") as file:
    print(f"File name: {file.name}")
    print(f"Mode: {file.mode}")
    print(f"Closed: {file.closed}")

# After with block, file is closed
print(f"Closed after with: {file.closed}")


# ============================================================================
# COUNTING LINES, WORDS, CHARACTERS
# ============================================================================

def count_file_contents(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
            lines = content.count('\n')
            words = len(content.split())
            chars = len(content)
            
            print(f"File: {filename}")
            print(f"Lines: {lines}")
            print(f"Words: {words}")
            print(f"Characters: {chars}")
    except FileNotFoundError:
        print(f"File {filename} not found!")

# count_file_contents("sample.txt")


# ============================================================================
# READING SPECIFIC LINES
# ============================================================================

def read_specific_lines(filename, line_numbers):
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
            for line_num in line_numbers:
                if 0 < line_num <= len(lines):
                    print(f"Line {line_num}: {lines[line_num-1]}", end="")
    except FileNotFoundError:
        print(f"File {filename} not found!")

# read_specific_lines("sample.txt", [1, 3, 5])


# ============================================================================
# PROCESSING FILE LINE BY LINE WITH CONDITIONS
# ============================================================================

def process_file(filename):
    try:
        with open(filename, "r") as infile, open("processed.txt", "w") as outfile:
            for line in infile:
                # Skip empty lines
                if line.strip():
                    # Convert to uppercase
                    processed = line.upper()
                    outfile.write(processed)
    except FileNotFoundError:
        print(f"File {filename} not found!")

# process_file("sample.txt")


# ============================================================================
# READING CSV FILE (SIMPLE)
# ============================================================================

def read_csv_simple(filename):
    try:
        with open(filename, "r") as file:
            for line in file:
                fields = line.strip().split(",")
                print(f"Fields: {fields}")
    except FileNotFoundError:
        print(f"File {filename} not found!")

# read_csv_simple("data.csv")


# ============================================================================
# READING JSON FILE
# ============================================================================

import json

def read_json(filename):
    try:
        with open(filename, "r") as file:
            data = json.load(file)
            print(data)
            return data
    except FileNotFoundError:
        print(f"File {filename} not found!")
    except json.JSONDecodeError:
        print("Invalid JSON format!")

# data = read_json("data.json")


# ============================================================================
# WRITING JSON FILE
# ============================================================================

def write_json(filename, data):
    try:
        with open(filename, "w") as file:
            json.dump(data, file, indent=2)
            print(f"Data written to {filename}")
    except IOError:
        print(f"Error writing to {filename}")

# data = {"name": "John", "age": 25}
# write_json("data.json", data)


# ============================================================================
# COPYING FILE
# ============================================================================

def copy_file(source, destination):
    try:
        with open(source, "r") as infile:
            content = infile.read()
        
        with open(destination, "w") as outfile:
            outfile.write(content)
        
        print(f"File copied: {source} -> {destination}")
    except FileNotFoundError:
        print(f"Source file {source} not found!")
    except IOError as e:
        print(f"Error: {e}")

# copy_file("sample.txt", "sample_copy.txt")


# ============================================================================
# CREATING BACKUP FILE
# ============================================================================

import shutil
from datetime import datetime

def backup_file(filename):
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"{filename}.backup_{timestamp}"
        shutil.copy2(filename, backup_name)
        print(f"Backup created: {backup_name}")
    except FileNotFoundError:
        print(f"File {filename} not found!")

# backup_file("important.txt")
