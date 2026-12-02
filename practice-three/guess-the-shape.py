import math
from abc import ABC, abstractmethod


# ==========================================
# کلاس والد اشکال هندسی
# ==========================================

class GeometricShape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass

    @abstractmethod
    def calculate_perimeter(self):
        pass

    @abstractmethod
    def draw(self):
        pass

    def show(self):
        print("\n========== SHAPE ==========\n")
        self.draw()
        print("\n===========================\n")


# ==========================================
# کلاس مربع
# ==========================================

class Square(GeometricShape):

    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side ** 2

    def calculate_perimeter(self):
        return 4 * self.side

    def draw(self):
        size = max(1, int(self.side))

        for i in range(size):
            print("* " * size)


# ==========================================
# کلاس مستطیل
# ==========================================

class Rectangle(GeometricShape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

    def calculate_perimeter(self):
        return 2 * (self.length + self.width)

    def draw(self):
        length = max(1, int(self.length))
        width = max(1, int(self.width))

        for i in range(width):
            print("* " * length)


# ==========================================
# کلاس مثلث
# ==========================================

class Triangle(GeometricShape):

    def __init__(self, base, height, side1, side2):
        self.base = base
        self.height = height
        self.side1 = side1
        self.side2 = side2

    def calculate_area(self):
        return (self.base * self.height) / 2

    def calculate_perimeter(self):
        return self.base + self.side1 + self.side2

    def draw(self):
        height = max(1, int(self.height))

        for i in range(1, height + 1):
            print(" " * (height - i) + "* " * i)


# ==========================================
# کلاس لوزی
# ==========================================

class Diamond(GeometricShape):

    def __init__(self, diagonal1, diagonal2, side):
        self.diagonal1 = diagonal1
        self.diagonal2 = diagonal2
        self.side = side

    def calculate_area(self):
        return (self.diagonal1 * self.diagonal2) / 2

    def calculate_perimeter(self):
        return 4 * self.side

    def draw(self):

        height = max(2, int(self.diagonal2 / 2))
        width = max(2, int(self.diagonal1 / 2))

        # قسمت بالایی لوزی
        for i in range(height + 1):

            stars = round(width * (i / height))
            spaces = width - stars

            print(" " * (spaces * 2) + "* " * (2 * stars + 1))

        # قسمت پایینی لوزی
        for i in range(height - 1, -1, -1):

            stars = round(width * (i / height))
            spaces = width - stars

            print(" " * (spaces * 2) + "* " * (2 * stars + 1))


# ==========================================
# کلاس هشت ضلعی
# ==========================================

class Octagon(GeometricShape):

    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return 2 * (1 + math.sqrt(2)) * self.side ** 2

    def calculate_perimeter(self):
        return 8 * self.side

    def draw(self):

        size = max(3, int(self.side))

        for y in range(size):

            spaces = abs(y - size // 2) // 2
            stars = size - 2 * spaces

            print("  " * spaces + "* " * stars)


# ==========================================
# دریافت ورودی معتبر
# ==========================================

def get_positive_number(message):

    while True:

        try:
            number = float(input(message))

            if number <= 0:
                print("Number must be greater than zero!")

            else:
                return number

        except ValueError:
            print("Invalid input! Please enter a number.")


# ==========================================
# ساخت شکل موردنظر
# ==========================================

def create_shape():

    print("\n========== GEOMETRIC SHAPES ==========")
    print("1. Square")
    print("2. Rectangle")
    print("3. Triangle")
    print("4. Diamond")
    print("5. Octagon")
    print("0. Exit")

    choice = input("\nSelect a shape: ")

    if choice == "1":

        side = get_positive_number("Enter square side: ")
        return Square(side)

    elif choice == "2":

        length = get_positive_number("Enter rectangle length: ")
        width = get_positive_number("Enter rectangle width: ")

        return Rectangle(length, width)

    elif choice == "3":

        base = get_positive_number("Enter triangle base: ")
        height = get_positive_number("Enter triangle height: ")
        side1 = get_positive_number("Enter first side: ")
        side2 = get_positive_number("Enter second side: ")

        if not (
            side1 + side2 > base
            and side1 + base > side2
            and side2 + base > side1
        ):
            print("Invalid triangle sides!")
            return None

        return Triangle(base, height, side1, side2)

    elif choice == "4":

        diagonal1 = get_positive_number("Enter first diagonal: ")
        diagonal2 = get_positive_number("Enter second diagonal: ")
        side = get_positive_number("Enter diamond side: ")

        expected_side = math.sqrt(
            (diagonal1 / 2) ** 2 +
            (diagonal2 / 2) ** 2
        )

        if not math.isclose(side, expected_side, rel_tol=1e-9):
            print("Invalid diamond dimensions!")
            return None

        return Diamond(diagonal1, diagonal2, side)

    elif choice == "5":

        side = get_positive_number("Enter octagon side: ")
        return Octagon(side)

    elif choice == "0":

        return "EXIT"

    else:

        print("Invalid choice!")
        return None


# ==========================================
# نمایش نتایج
# ==========================================

def display_results(shape):

    shape.show()

    print("========== CALCULATIONS ==========")

    print(f"Area      : {shape.calculate_area():.2f}")

    print(f"Perimeter : {shape.calculate_perimeter():.2f}")

    print("==================================")


# ==========================================
# برنامه اصلی
# ==========================================

def main():

    while True:

        shape = create_shape()

        if shape == "EXIT":
            print("\nGoodbye!")
            break

        if shape is None:
            continue

        display_results(shape)


# ==========================================
# اجرای برنامه
# ==========================================

if __name__ == "__main__":
    main()