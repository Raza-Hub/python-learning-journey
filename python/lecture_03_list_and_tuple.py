"""
Lecture 3: Lists and Tuples

Topics covered:
    1. Creating lists and indexing
    2. Lists are mutable
    3. Slicing
    4. Common list methods
    5. Tuples (immutable sequences)
    6. Practice problems
"""


def list_basics():
    marks = [3, 23, 45, 56, 5]

    print("Marks:", marks)
    print("Item at index 4:", marks[4])    # 5

    # Lists are mutable: we can change an item in place
    marks[4] = 50
    print("After update:", marks[4])       # 50


def list_slicing():
    marks = [3, 23, 45, 56, 50]

    print("marks[1:4]:", marks[1:4])       # [23, 45, 56]
    print("marks[1:]:", marks[1:])         # [23, 45, 56, 50]
    print("marks[:4]:", marks[:4])         # [3, 23, 45, 56]
    print("marks[-4:-1]:", marks[-4:-1])   # [23, 45, 56]


def list_methods():
    marks = [3, 23, 45, 56, 50]

    marks.append(56)
    print("append(56):", marks)

    marks.sort()
    print("sort():", marks)

    marks.sort(reverse=True)
    print("sort(reverse=True):", marks)

    fruits = ["banana", "lichi", "apple"]
    fruits.sort(reverse=True)
    print("Fruits Z to A:", fruits)

    letters = ["c", "f", "i", "b"]
    letters.reverse()
    print("reverse():", letters)

    numbers = [2, 3, 5]
    numbers.insert(1, 8)                   # insert 8 at index 1
    print("insert(1, 8):", numbers)

    values = [4, 5, 7, 9, 23, 54]
    values.remove(5)                       # removes the first 5 (by value)
    print("remove(5):", values)

    values.pop(2)                          # removes the item at index 2
    print("pop(2):", values)


def tuple_basics():
    numbers = (1, 4, 5, 6, 5)

    print("Tuple:", numbers)
    print("numbers[1:3]:", numbers[1:3])          # (4, 5)
    print("Index of 4:", numbers.index(4))        # 1
    print("Count of 5:", numbers.count(5))        # 2

    # A single-item tuple needs a trailing comma
    not_a_tuple = (5)
    single_item = (5,)
    print(type(not_a_tuple).__name__, type(single_item).__name__)   # int tuple


# ---------------------------------------------------------------------------
# Practice problems
# ---------------------------------------------------------------------------

def favourite_movies():
    """Ask the user for 3 favourite movies and store them in a list."""
    movies = []
    for position in ("first", "second", "third"):
        movies.append(input(f"Enter your {position} favourite movie: "))

    print("Your favourite movies:", movies)


def is_palindrome(items):
    """Return True if the list reads the same forwards and backwards."""
    return items == items[::-1]


def count_a_grades():
    """Count how many students got an "A" grade."""
    grades = ("C", "D", "A", "A", "B", "B", "A")
    print('Students with "A":', grades.count("A"))    # 3


def sort_grades():
    """Store the grades in a list and sort them from A to D."""
    grades = ["C", "D", "A", "A", "B", "B", "A"]
    grades.sort()
    print("Sorted grades:", grades)


def main():
    list_basics()
    list_slicing()
    list_methods()
    tuple_basics()

    for sample in (["s", "h", "g", "h", "h"], [1, 2, 3, 2, 1]):
        result = "is" if is_palindrome(sample) else "is not"
        print(sample, result, "a palindrome")

    count_a_grades()
    sort_grades()
    favourite_movies()


if __name__ == "__main__":
    main()
