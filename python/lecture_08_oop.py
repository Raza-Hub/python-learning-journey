"""
Lecture 8: Object-Oriented Programming (OOP)

Topics covered:
    1. Classes and objects
    2. Class attributes vs object (instance) attributes
    3. The constructor: __init__ and self
    4. Default values in the constructor
    5. Methods
    6. Static methods
    7. Practice problems
"""


# ---------------------------------------------------------------------------
# Classes, objects and attributes
# ---------------------------------------------------------------------------

class Car:
    """A class is a blueprint; each object made from it is an instance."""
    color = "Blue"      # class attribute: shared by every Car
    brand = "BMW"


class Student:
    college_name = "Al-Falah College"     # class attribute: same for all students

    # Python has no constructor overloading: if a class defines __init__
    # twice, the second one silently replaces the first. Default values
    # give us one constructor that works with or without arguments.
    def __init__(self, name="Anonymous", marks=0):
        self.name = name        # object attribute: different for each student
        self.marks = marks

    def welcome(self):
        print("Welcome back,", self.name)

    def get_marks(self):
        return self.marks


def classes_and_objects():
    car = Car()
    print("Car:", car.color, car.brand)

    s1 = Student("Ali", 45)
    s2 = Student("Raza", 68)
    s3 = Student()              # uses the default values

    for student in (s1, s2, s3):
        print(student.name, student.marks, student.college_name)


def methods():
    student = Student("Ali", 76)
    student.welcome()
    print("Marks:", student.get_marks())


# ---------------------------------------------------------------------------
# Practice problems
# ---------------------------------------------------------------------------

class ReportCard:
    """Takes a name and the marks of 3 subjects, and works out the average."""

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    @staticmethod
    def school_motto():
        # A static method does not use self, so it needs no object data
        print("Learn, practise, repeat.")


class Account:
    """A simple bank account with credit and debit."""

    def __init__(self, account_number, balance=0):
        self.account_number = account_number    # each account has its own
        self.balance = balance

    def credit(self, amount):
        self.balance += amount
        print(f"Credited {amount}. Balance: {self.balance}")

    def debit(self, amount):
        if amount > self.balance:
            print(f"Cannot debit {amount}: balance is only {self.balance}")
            return
        self.balance -= amount
        print(f"Debited {amount}. Balance: {self.balance}")


def main():
    classes_and_objects()
    methods()

    report = ReportCard("Ali Raza", [10, 20, 30])
    print(f"{report.name}'s average: {report.average():.2f}")     # 20.00
    ReportCard.school_motto()

    account = Account(10101, 23)
    print("Account", account.account_number, "opened with", account.balance)
    account.credit(45)      # 68
    account.debit(8)        # 60
    account.debit(100)      # refused: not enough balance


if __name__ == "__main__":
    main()
