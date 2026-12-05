"""
Lecture 6: Functions and Recursion

Topics covered:
    1. Why functions: stop repeating the same code
    2. Parameters and return values
    3. Functions that return nothing (void functions)
    4. Built-in vs user-defined functions
    5. Default parameters
    6. Recursion: a function that calls itself
    7. Practice problems
"""

PKR_PER_USD = 271   # example exchange rate; real rates change daily


# ---------------------------------------------------------------------------
# Functions
# ---------------------------------------------------------------------------

def why_functions():
    # Without a function, the same two lines are copied again and again:
    #     total = a + b
    #     print(total)
    # With a function, we write the logic once and call it many times.
    print("4 + 6 =", add(4, 6))
    print("3 + 8 =", add(3, 8))
    print("3 + 5 =", add(3, 5))


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def average_of_three(a, b, c):
    """Return the average of three numbers."""
    return (a + b + c) / 3


def say_hello():
    """A void function: it does a job but returns nothing (None)."""
    print("Hello World")


def built_in_functions():
    # Built-in functions come with Python; we do not have to define them
    print("len('Ali Raza'):", len("Ali Raza"))           # 8
    print("type('text'):", type("text").__name__)        # str
    print("range(2, 7, 2):", list(range(2, 7, 2)))       # [2, 4, 6]

    # print() has optional parameters too, like end
    print("Same", end=" ")
    print("line")


def product(a=4, b=2):
    """Default parameters: used when the caller leaves a value out."""
    return a * b


def default_parameters():
    print("product(3, 4):", product(3, 4))     # 12, both values given
    print("product(5):", product(5))           # 10, b uses its default
    print("product():", product())            # 8, both use defaults


# ---------------------------------------------------------------------------
# Recursion
# ---------------------------------------------------------------------------

def countdown(n):
    """Print n down to 1, then 'Lift off!'.

    Every recursive function needs a base case that stops it,
    otherwise it calls itself forever (RecursionError).
    """
    if n == 0:                  # base case
        print("Lift off!")
        return
    print(n)
    countdown(n - 1)            # recursive call with a smaller problem


def factorial_recursive(n):
    """Return n! using recursion: n! = n x (n - 1)!"""
    if n <= 1:                  # 0! and 1! are both 1
        return 1
    return n * factorial_recursive(n - 1)


# ---------------------------------------------------------------------------
# Practice problems
# ---------------------------------------------------------------------------

def print_lengths(items):
    """Print the length of every string in a list."""
    for item in items:
        print(f"{item}: {len(item)}")


def print_on_one_line(items):
    """Print the items of a list on one line."""
    for item in items:
        print(item, end=" ")
    print()


def factorial_loop(n):
    """Return n! using a for loop."""
    result = 1
    for number in range(1, n + 1):      # n + 1 so that n is included
        result *= number
    return result


def pkr_to_usd(pkr):
    """Convert Pakistani rupees to US dollars."""
    return pkr / PKR_PER_USD


def sum_recursive(n):
    """Return 1 + 2 + ... + n using recursion."""
    if n == 0:
        return 0
    return n + sum_recursive(n - 1)


def print_list_recursive(items, index=0):
    """Print each item of a list, one per line, using recursion."""
    if index == len(items):     # base case: past the last item
        return
    print(items[index])
    print_list_recursive(items, index + 1)


def main():
    cities = ["Lahore", "Faisalabad", "Sialkot", "Karachi"]
    heroes = ["Shan", "Iron Man", "Thor", "Vision"]

    why_functions()
    print("Average of 4, 6, 7:", round(average_of_three(4, 6, 7), 2))
    say_hello()
    built_in_functions()
    default_parameters()

    countdown(5)
    print("5! (recursion):", factorial_recursive(5))       # 120

    print_lengths(cities)
    print_on_one_line(heroes)
    print("6! (loop):", factorial_loop(6))                 # 720
    print(f"20000 PKR = {pkr_to_usd(20000):.2f} USD")
    print("Sum of first 5 numbers:", sum_recursive(5))     # 15
    print_list_recursive(heroes)


if __name__ == "__main__":
    main()
