"""
Lecture 4: Dictionaries and Sets

Topics covered:
    1. Creating dictionaries (key: value pairs)
    2. Accessing, updating and nesting values
    3. Dictionary methods: keys, values, items, get, update
    4. Sets: unique, unordered collections
    5. Set methods: add, remove, pop, clear, union, intersection
    6. Practice problems
"""


def dictionary_basics():
    student = {
        "name": "Ali Raza",
        "age": 23,
        "is_adult": True,
        "marks": [98, 76, 56],
        "score": {"chem": 34, "py": 87, "eng": 43},
        67.4: 45,       # keys can be any immutable type, not only strings
    }

    print("Name:", student["name"])

    # Dictionaries are mutable: assigning to an existing key updates it
    student["age"] = 45
    print("Updated student:", student)

    # Nested dictionary: chain the keys
    student["score"]["chem"] = 78
    print("Score:", student["score"])


def empty_dictionary():
    profile = {}
    profile["name"] = "RazaHub"     # assigning to a new key adds it
    print("Profile:", profile)


def dictionary_methods():
    student = {"name": "Ali Raza", "age": 23, "score": {"chem": 78, "py": 87}}

    print("keys():", student.keys())
    print("values():", student.values())
    print("values() as list:", list(student.values()))
    print("Number of pairs:", len(student))
    print("items():", student.items())

    first_pair = list(student.items())[0]
    print("First pair:", first_pair)            # ('name', 'Ali Raza')

    # student["city"] would raise a KeyError; get() returns None instead
    print("get('name'):", student.get("name"))
    print("get('city'):", student.get("city"))  # None

    # update() adds new keys and overwrites existing ones
    student.update({"name": "Hamza", "year": 2026})
    print("After update():", student)


def set_basics():
    # Duplicates are removed automatically, and order is not guaranteed
    collection = {1, 2, 2, 3, "Ali Raza", 5}
    print("Set:", collection)

    # {} creates an empty dictionary, not a set; use set() instead
    print("type({}):", type({}).__name__)           # dict
    print("type(set()):", type(set()).__name__)     # set

    collection.add(4)
    print("add(4):", collection)

    collection.remove(4)
    print("remove(4):", collection)

    removed = collection.pop()          # removes an arbitrary item
    print("pop() removed:", removed)

    collection.clear()
    print("clear():", collection)       # set()


def set_operations():
    set1 = {1, 2, 3}
    set2 = {3, 4, 5}

    print("union:", set1.union(set2))                 # {1, 2, 3, 4, 5}
    print("intersection:", set1.intersection(set2))   # {3}


# ---------------------------------------------------------------------------
# Practice problems
# ---------------------------------------------------------------------------

def word_meanings():
    """Store words and their meanings; a word can have several meanings."""
    meanings = {
        "table": ["a piece of furniture", "list of facts & figures"],
        "cat": ["a small animal"],
    }

    for word, definitions in meanings.items():
        print(f"{word}: {', '.join(definitions)}")


def classrooms_needed():
    """One classroom per subject: count the unique subjects."""
    subjects = [
        "python", "c++", "java", "python", "javascript",
        "java", "python", "java", "c++", "c",
    ]
    print("Classrooms needed:", len(set(subjects)))    # 5


def store_subject_marks():
    """Read 3 subjects and their marks into a dictionary, one at a time."""
    marks = {}
    for position in ("first", "second", "third"):
        subject = input(f"Enter the {position} subject name: ")
        marks[subject] = int(input(f"Enter marks for {subject}: "))

    print("Marks:", marks)


def keep_9_and_9_point_0():
    """Store 9 and 9.0 as separate values in a set.

    Python treats 9 == 9.0 (and they share a hash), so a plain set keeps
    only one of them. Making the values different fixes that.
    """
    print("Plain set:", {9, 9.0})                       # {9}

    # Solution 1: store one of them as a string
    print("Using a string:", {9, "9.0"})

    # Solution 2: pair each value with a label in a tuple
    print("Using tuples:", {("int", 9), ("float", 9.0)})


def main():
    dictionary_basics()
    empty_dictionary()
    dictionary_methods()
    set_basics()
    set_operations()

    word_meanings()
    classrooms_needed()
    keep_9_and_9_point_0()
    store_subject_marks()


if __name__ == "__main__":
    main()
