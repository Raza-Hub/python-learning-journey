"""
Lecture 1: Python Basics

Topics covered:
    1. Printing output
    2. Variables
    3. Data types
    4. Arithmetic operators
    5. Comparison operators
    6. Assignment operators
    7. Logical operators
    8. Type conversion and type casting
    9. Taking user input
   10. Practice problems
"""


def printing_output():
    print("Hello World")


def variables():
    full_name = "Ali Raza"
    age = 28
    previous_age = age  # copies the value, not a link to `age`
    age = 45
    price = 45.67

    print("Name:", full_name)
    print("Previous age:", previous_age)  # still 28
    print("Current age:", age)            # 45
    print("Price:", price)


def data_types():
    name = "Ali Raza"
    age = 28
    price = 45.67
    is_student = False
    nothing = None

    print(type(name))        # <class 'str'>
    print(type(age))         # <class 'int'>
    print(type(price))       # <class 'float'>
    print(type(is_student))  # <class 'bool'>
    print(type(nothing))     # <class 'NoneType'>


def arithmetic_operators():
    first_number = 5
    second_number = 2

    print("Addition:      ", first_number + second_number)   # 7
    print("Subtraction:   ", first_number - second_number)   # 3
    print("Multiplication:", first_number * second_number)   # 10
    print("Division:      ", first_number / second_number)   # 2.5
    print("Modulus:       ", first_number % second_number)   # 1
    print("Power:         ", first_number ** second_number)  # 25


def comparison_operators():
    first_number = 5
    second_number = 2

    print("Equal:           ", first_number == second_number)
    print("Not equal:       ", first_number != second_number)
    print("Less than:       ", first_number < second_number)
    print("Greater than:    ", first_number > second_number)
    print("Greater or equal:", first_number >= second_number)
    print("Less or equal:   ", first_number <= second_number)


def assignment_operators():
    number = 10
    number = number + 10  # 20
    number += 10          # 30
    print("After += 10:", number)

    number -= 10
    print("After -= 10:", number)   # 20
    number *= 10
    print("After *= 10:", number)   # 200
    number /= 10
    print("After /= 10:", number)   # 20.0
    number **= 2
    print("After **= 2:", number)   # 400.0
    number %= 7
    print("After %= 7: ", number)   # 1.0


def logical_operators():
    first_number = 50
    second_number = 20

    print("not False:", not False)
    print("not (50 > 20):", not (first_number > second_number))
    print("True and False:", True and False)
    print("False or True:", False or True)


def type_conversion():
    # Implicit conversion: Python turns the int into a float automatically
    whole_number = 2
    decimal_number = 4.24
    print("int + float:", whole_number + decimal_number)  # 6.24

    # "2" + 4.23 would raise a TypeError: Python won't mix str and float


def type_casting():
    # Explicit conversion with int(), float(), str()
    # Note: `number = 1,` (with a trailing comma) would create a tuple (1,)
    number = 1
    number_text = "2"
    converted_number = int(number_text)
    print("Total:", number + converted_number)  # 3


def user_input():
    # input() always returns a string, so convert it when you need a number
    user_name = input("Enter your name: ")
    print("Hello,", user_name)

    user_age = int(input("Enter your age: "))
    print("Your age is", user_age)


# ---------------------------------------------------------------------------
# Practice problems
# ---------------------------------------------------------------------------

def sum_of_two_numbers():
    """Take two numbers as input and print their sum."""
    first_number = int(input("Enter the first number: "))
    second_number = int(input("Enter the second number: "))
    print("Sum:", first_number + second_number)


def area_of_square():
    """Take the side of a square as input and print its area."""
    side_length = float(input("Enter the side length of the square: "))
    print("Square area:", side_length * side_length)


def average_of_two_numbers():
    """Take two decimal numbers as input and print their average."""
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
    print("Average:", (first_number + second_number) / 2)


def is_first_greater():
    """Print True if the first number is greater or equal, otherwise False."""
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
    print("Is the first number greater or equal?", first_number >= second_number)


def main():
    printing_output()
    variables()
    data_types()
    arithmetic_operators()
    comparison_operators()
    assignment_operators()
    logical_operators()
    type_conversion()
    type_casting()
    user_input()

    sum_of_two_numbers()
    area_of_square()
    average_of_two_numbers()
    is_first_greater()


if __name__ == "__main__":
    main()
