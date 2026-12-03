"""
Lecture 2: Strings and Conditional Statements

Topics covered:
    1. String concatenation and length
    2. Indexing (positive and negative)
    3. Slicing
    4. Common string methods
    5. if / elif / else
    6. Nested conditions
    7. Practice problems
"""


def string_basics():
    first_name = "Ali"
    last_name = "Raza"
    full_name = first_name + " " + last_name

    print("Full name:", full_name)       # Ali Raza
    print("Length:", len(full_name))     # 8


def indexing():
    full_name = "Ali Raza"

    print("First character:", full_name[0])                    # A
    print("Second to last:", full_name[len(full_name) - 2])    # z
    print("Last character:", full_name[-1])                    # a


def slicing():
    full_name = "Ali Raza"

    # The end index is not included: [2:6] gives positions 2, 3, 4, 5
    print("full_name[2:6]:", full_name[2:6])    # "i Ra"
    print("full_name[-5:-2]:", full_name[-5:-2])  # " Ra"


def string_methods():
    sentence = "i am a coder."

    print(sentence.endswith("er."))                   # True
    print(sentence.capitalize())                      # I am a coder.
    print(sentence.count("am"))                       # 1
    print(sentence.replace("coder", "programmer"))    # i am a programmer.
    print(sentence.find("tgg"))                       # -1 (not found)


def if_elif_else():
    age = 23

    if age >= 18:
        print("Can vote and apply for an ID card")
        print("Can drive a car")
    elif age >= 15:
        print("Can drive a scooter")
    else:
        print("Cannot vote or drive")


def nested_conditions():
    age = 23

    if age >= 18:
        if age >= 80:
            print("Cannot drive")
        else:
            print("Can drive")
    else:
        print("Cannot drive")


# ---------------------------------------------------------------------------
# Practice problems
# ---------------------------------------------------------------------------

def name_length():
    """Take a name as input and print its length."""
    user_name = input("Enter your name: ")
    print("Length of your name:", len(user_name))


def count_dollar_signs():
    """Take a string as input and count how many '$' it contains."""
    text = input("Enter some text: ")
    print("Number of $ signs:", text.count("$"))


def even_or_odd():
    """Check whether a number is even or odd."""
    number = int(input("Enter a number: "))

    if number % 2 == 0:
        print("The number is even")
    else:
        print("The number is odd")


def greatest_of_three():
    """Find the greatest of three numbers entered by the user."""
    first_number = int(input("Enter the first number: "))
    second_number = int(input("Enter the second number: "))
    third_number = int(input("Enter the third number: "))

    if first_number >= second_number and first_number >= third_number:
        print("The first number is the greatest")
    elif second_number >= third_number:
        print("The second number is the greatest")
    else:
        print("The third number is the greatest")


def is_multiple_of_seven():
    """Check whether a number is a multiple of 7."""
    number = int(input("Enter a number: "))

    if number % 7 == 0:
        print(number, "is a multiple of 7")
    else:
        print(number, "is not a multiple of 7")


def main():
    string_basics()
    indexing()
    slicing()
    string_methods()
    if_elif_else()
    nested_conditions()

    name_length()
    count_dollar_signs()
    even_or_odd()
    greatest_of_three()
    is_multiple_of_seven()


if __name__ == "__main__":
    main()
