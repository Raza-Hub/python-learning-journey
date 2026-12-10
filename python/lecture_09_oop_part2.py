"""
Lecture 9: Object-Oriented Programming, Part 2

Topics covered:
    1. The del keyword
    2. Private attributes and methods (name mangling)
    3. Inheritance: single, multi-level and multiple
    4. super()
    5. Class methods (@classmethod)
    6. Properties (@property)
    7. Polymorphism and operator overloading (dunder methods)
    8. Practice problems
"""

import math


# ---------------------------------------------------------------------------
# del keyword
# ---------------------------------------------------------------------------

class Student:
    def __init__(self, name):
        self.name = name


def del_keyword():
    student = Student("Ali Raza")
    print("Name:", student.name)

    del student.name            # delete one attribute
    print("Has name after del:", hasattr(student, "name"))     # False

    del student                 # delete the whole object; using it now is a NameError


# ---------------------------------------------------------------------------
# Private attributes and methods
# ---------------------------------------------------------------------------

class Account:
    def __init__(self, account_number, password):
        self.account_number = account_number    # public
        self.__password = password              # private: two leading underscores

    def __mask_password(self):                  # private method
        return "*" * len(self.__password)

    def show(self):
        # Private members can still be used INSIDE the class
        print(f"Account {self.account_number}, password {self.__mask_password()}")


def private_members():
    account = Account("12345", "Hgy6yT")
    account.show()

    # account.__password raises AttributeError outside the class.
    # Python does not truly hide it: it renames it to _Account__password
    # ("name mangling"). It is a strong hint, not a lock.
    print("Can see __password directly:", hasattr(account, "__password"))   # False


# ---------------------------------------------------------------------------
# Inheritance and super()
# ---------------------------------------------------------------------------

class Car:
    def __init__(self, fuel):
        self.fuel = fuel

    @staticmethod
    def start():
        print("Car is starting")

    @staticmethod
    def stop():
        print("Car is stopping")


class ToyotaCar(Car):                   # single inheritance: ToyotaCar -> Car
    def __init__(self, fuel, model):
        super().__init__(fuel)          # let the parent set up its own attributes
        self.model = model


class Fortuner(ToyotaCar):              # multi-level: Fortuner -> ToyotaCar -> Car
    def __init__(self, fuel, variant):
        super().__init__(fuel, "Fortuner")
        self.variant = variant


class A:
    var_a = "variable of class A"


class B:
    var_b = "variable of class B"


class C(A, B):                          # multiple inheritance: C gets A and B
    var_c = "variable of class C"


def inheritance():
    car = Fortuner("diesel", "Legender")
    car.start()                         # inherited from Car
    print(f"{car.model} {car.variant}, fuel: {car.fuel}")

    c = C()
    print(c.var_a, "|", c.var_b, "|", c.var_c)


# ---------------------------------------------------------------------------
# Class methods
# ---------------------------------------------------------------------------

class Person:
    name = "Anonymous"

    @classmethod
    def change_name(cls, name):
        # cls is the class itself, so this changes the CLASS attribute
        # for every Person, not just one object
        cls.name = name


def class_methods():
    person = Person()
    person.change_name("Ali Raza")
    print("person.name:", person.name)      # Ali Raza
    print("Person.name:", Person.name)      # Ali Raza


# ---------------------------------------------------------------------------
# Properties
# ---------------------------------------------------------------------------

class Result:
    def __init__(self, physics, chemistry, maths):
        self.physics = physics
        self.chemistry = chemistry
        self.maths = maths

    @property
    def percentage(self):
        # Calculated every time it is read, so it never goes out of date.
        # Storing it once in __init__ would keep the OLD value after a change.
        return round((self.physics + self.chemistry + self.maths) / 3, 2)


def properties():
    result = Result(98, 97, 95)
    print("Percentage:", result.percentage, "%")    # 96.67

    result.physics = 56
    print("After changing physics:", result.percentage, "%")    # 82.67, updated


# ---------------------------------------------------------------------------
# Polymorphism: operator overloading
# ---------------------------------------------------------------------------

class Complex:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __add__(self, other):           # runs for: self + other
        return Complex(self.real + other.real, self.imaginary + other.imaginary)

    def __sub__(self, other):           # runs for: self - other
        return Complex(self.real - other.real, self.imaginary - other.imaginary)

    def __str__(self):                  # runs for: print(self)
        return f"{self.real} + {self.imaginary}i"


def operator_overloading():
    num1 = Complex(3, 6)
    num2 = Complex(1, 2)
    print("num1:", num1)                # 3 + 6i
    print("num2:", num2)                # 1 + 2i
    print("num1 + num2:", num1 + num2)  # 4 + 8i
    print("num1 - num2:", num1 - num2)  # 2 + 4i


# ---------------------------------------------------------------------------
# Practice problems
# ---------------------------------------------------------------------------

class Circle:
    """A circle with radius r."""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Employee:
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary

    def show_details(self):
        print("Role:", self.role)
        print("Department:", self.department)
        print(f"Salary: {self.salary:,}")


class Engineer(Employee):
    """An Employee whose role is always Engineer."""

    def __init__(self, name, age, salary):
        super().__init__("Engineer", "IT", salary)
        self.name = name
        self.age = age

    def show_details(self):             # overrides the parent method
        print("Name:", self.name)
        print("Age:", self.age)
        super().show_details()          # then reuses the parent version


class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, other):            # runs for: self > other
        return self.price > other.price


def practice():
    circle = Circle(21)
    print(f"Circle area: {circle.area():.2f}")              # 1385.44
    print(f"Circle perimeter: {circle.perimeter():.2f}")    # 131.95

    Employee("Supervisor", "IT", 60000).show_details()
    Engineer("Ali Raza", 28, 60000).show_details()

    laptop = Order("Laptop", 567)
    mouse = Order("Mouse", 89)
    print("Laptop costs more than mouse:", laptop > mouse)  # True


def main():
    del_keyword()
    private_members()
    inheritance()
    class_methods()
    properties()
    operator_overloading()
    practice()


if __name__ == "__main__":
    main()
