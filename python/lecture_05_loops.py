"""
Lecture 5: Loops

Topics covered:
    1. while loops (counting up and down)
    2. Infinite loops and how to avoid them
    3. break and continue
    4. for loops over lists and tuples
    5. for ... else
    6. range(start, stop, step)
    7. Practice problems
"""

SQUARES = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


def while_loop_basics():
    i = 1
    while i <= 5:
        print("Counting up:", i)
        i += 1

    i = 5
    while i >= 1:
        print("Counting down:", i)
        i -= 1

    # Infinite loop warning: if the counter moves away from the stop
    # condition, the loop never ends. For example:
    #     i = 5
    #     while i <= 6:
    #         i -= 1      # i keeps getting smaller, so i <= 6 is always True


def break_and_continue():
    # continue skips the rest of this round and jumps to the next one
    print("Even numbers from 0 to 10:")
    for i in range(11):
        if i % 2 != 0:
            continue            # odd number: skip the print below
        print(i, end=" ")
    print()

    # break stops the loop completely
    for value in [2, 3, 4, 5, 6]:
        if value == 4:
            print("Found 4, stopping the loop")
            break


def for_else():
    # The else block runs only if the loop finished WITHOUT hitting break
    for value in [2, 3, 5, 7]:
        if value == 4:
            print("Found 4")
            break
    else:
        print("4 is not in the list")


def for_loop_over_list():
    for item in SQUARES:
        print("Element:", item)


def range_examples():
    print("range(5):", list(range(5)))              # [0, 1, 2, 3, 4]
    print("range(5, 10):", list(range(5, 10)))      # [5, 6, 7, 8, 9]
    print("range(5, 10, 2):", list(range(5, 10, 2)))  # [5, 7, 9]


# ---------------------------------------------------------------------------
# Practice problems
# ---------------------------------------------------------------------------

def print_1_to_100():
    """Print 1 to 100, first with while, then with for."""
    i = 1
    while i <= 100:
        print(i, end=" ")
        i += 1
    print()

    for number in range(1, 101):        # stop is not included, so use 101
        print(number, end=" ")
    print()


def print_100_to_1():
    """Print 100 down to 1 using a negative step."""
    for number in range(100, 0, -1):
        print(number, end=" ")
    print()


def multiplication_table(n):
    """Print the multiplication table of n."""
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")


def search_in_tuple(numbers, target):
    """Return the index of target in numbers, or -1 if it is not there."""
    for index, value in enumerate(numbers):
        if value == target:
            return index
    return -1


def sum_of_first_n(n):
    """Return 1 + 2 + ... + n."""
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


def factorial(n):
    """Return n! = 1 x 2 x ... x n."""
    result = 1
    for number in range(1, n + 1):
        result *= number
    return result


def main():
    while_loop_basics()
    break_and_continue()
    for_else()
    for_loop_over_list()
    range_examples()

    print_1_to_100()
    print_100_to_1()
    multiplication_table(3)
    print("Sum of first 5 numbers:", sum_of_first_n(5))     # 15
    print("Factorial of 5:", factorial(5))                  # 120

    target = int(input("Enter a number to search for: "))
    index = search_in_tuple(tuple(SQUARES), target)
    if index == -1:
        print(target, "was not found")
    else:
        print(target, "found at index", index)


if __name__ == "__main__":
    main()
