"""
Lecture 7: File Input / Output

Topics covered:
    1. Opening and closing files
    2. Reading: read(), read(n), readline()
    3. File modes: r, w, a, a+, x
    4. The with statement (closes the file for you)
    5. Deleting files with os.remove()
    6. Practice problems
"""

import os
from pathlib import Path

# Keep every file this lecture creates in one folder next to this script,
# so the code works no matter which folder you run it from.
FILES_DIR = Path(__file__).parent / "lecture_07_files"
DEMO_FILE = FILES_DIR / "demo.txt"
PRACTICE_FILE = FILES_DIR / "practice.txt"
NUMBERS_FILE = FILES_DIR / "numbers.txt"

# File modes:
#   "r"  read (default). Error if the file does not exist.
#   "w"  write. Creates the file, or EMPTIES it first if it exists.
#   "a"  append. Adds to the end of the file.
#   "a+" append and read.
#   "x"  create. Error if the file already exists.


def write_and_append():
    # Without "with", we must remember to call close() ourselves
    file = open(DEMO_FILE, "w")
    file.write("Line 1: written in 'w' mode (the file is created or emptied first)\n")
    file.close()

    file = open(DEMO_FILE, "a")
    file.write("Line 2: added in 'a' mode (appended to the end)\n")
    file.close()


def reading_files():
    file = open(DEMO_FILE, "r")
    print("readline():", file.readline().strip())    # first line only
    file.close()

    file = open(DEMO_FILE, "r")
    print("read(5):", file.read(5))                  # first 5 characters
    file.close()

    # with closes the file automatically, even if an error happens
    with open(DEMO_FILE, "r") as file:
        print("read():")
        print(file.read())


def deleting_files():
    temp_file = FILES_DIR / "temp.txt"
    temp_file.write_text("This file will be deleted")

    os.remove(temp_file)
    print("temp.txt exists after os.remove():", temp_file.exists())   # False


# ---------------------------------------------------------------------------
# Practice problems
# ---------------------------------------------------------------------------

def create_practice_file():
    """Create practice.txt with the given lines."""
    lines = [
        "Hi everyone",
        "We are learning File I/O",
        "Using java",
        "I like programming in java",
    ]
    with open(PRACTICE_FILE, "w") as file:
        file.write("\n".join(lines) + "\n")


def replace_word(path, old, new):
    """Replace every occurrence of old with new inside a file."""
    with open(path, "r") as file:
        data = file.read()

    # Strings cannot be changed in place: replace() returns a NEW string
    data = data.replace(old, new)

    with open(path, "w") as file:
        file.write(data)


def contains_word(path, word):
    """Return True if word appears anywhere in the file."""
    with open(path, "r") as file:
        return word in file.read()


def find_line_number(path, word):
    """Return the first line number that contains word, or -1."""
    with open(path, "r") as file:
        for line_number, line in enumerate(file, start=1):
            if word in line:
                return line_number
    return -1


def count_even_numbers(path):
    """Count the even numbers in a file of comma-separated numbers."""
    with open(path, "r") as file:
        numbers = [int(value) for value in file.read().strip().split(",")]

    evens = [number for number in numbers if number % 2 == 0]
    print("Even numbers:", evens)
    return len(evens)


def main():
    FILES_DIR.mkdir(exist_ok=True)

    write_and_append()
    reading_files()
    deleting_files()

    create_practice_file()
    replace_word(PRACTICE_FILE, "java", "python")
    print("After replace:")
    print(PRACTICE_FILE.read_text())

    print("Contains 'learning':", contains_word(PRACTICE_FILE, "learning"))
    print("'python' first appears on line:", find_line_number(PRACTICE_FILE, "python"))

    NUMBERS_FILE.write_text("12,3,45,56,78,97\n")
    print("How many even numbers:", count_even_numbers(NUMBERS_FILE))


if __name__ == "__main__":
    main()
