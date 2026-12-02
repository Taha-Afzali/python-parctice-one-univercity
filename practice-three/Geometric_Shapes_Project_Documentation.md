# Geometric Shapes

## 1. Project Overview

Geometric Shapes is a command-line application developed using Python
and Object-Oriented Programming (OOP). The application allows users to
select one of five geometric shapes, enter the required dimensions,
display the selected shape in the console using `*` characters, and
calculate its area and perimeter.

The project demonstrates how object-oriented programming can be used to
organize related data and behavior. A common abstract parent class
defines the interface for all shapes, while each child class implements
the calculations and drawing logic specific to its shape.

The application supports:

-   Square
-   Rectangle
-   Triangle
-   Diamond
-   Regular octagon

## 2. Project Features

   Option  Shape       Required Inputs
  -------- ----------- --------------------------------------------------
     1     Square      Side length
     2     Rectangle   Length and width
     3     Triangle    Base, height, and the other two side lengths
     4     Diamond     First diagonal, second diagonal, and side length
     5     Octagon     Side length
     0     Exit        None

Additional features:

-   Interactive command-line menu.
-   Displays the selected shape using `*` characters.
-   Calculates the area and perimeter of each shape.
-   Uses a shared `show()` method to display shapes.
-   Validates that numerical dimensions are greater than zero.
-   Handles invalid numerical input.
-   Checks the triangle inequality before creating a triangle.
-   Checks whether the three dimensions entered for a diamond are
    geometrically compatible.
-   Allows users to calculate multiple shapes without restarting the
    application.

## 3. Requirements

-   Python 3.10 or higher.
-   A terminal or command-line interface.
-   No third-party libraries required.

The project uses Python's built-in `math` module for mathematical
calculations and the `abc` module to define an abstract base class. Both
modules are included in the Python standard library.

## 4. How to Run

1.  Save the program in a Python file, for example
    `geometric_shapes.py`.
2.  Open a terminal.
3.  Navigate to the project directory.
4.  Execute the following command:

``` bash
python geometric_shapes.py
```

5.  Select a shape from the displayed menu.
6.  Enter the dimensions requested by the program.
7.  View the shape, its area, and its perimeter.

To exit the application, select option `0`.

## 5. Program Structure

The program is organized around one abstract parent class, five child
classes, and a set of functions that manage user interaction.

### GeometricShape Class

`GeometricShape` is the abstract parent class of all shapes. It inherits
from `ABC` and defines three abstract methods:

-   `calculate_area()`: Calculates and returns the area.
-   `calculate_perimeter()`: Calculates and returns the perimeter.
-   `draw()`: Prints the shape in the console.

It also provides a regular method named `show()`. This method prints a
heading, calls `self.draw()`, and prints a closing separator.

Because `draw()` is implemented separately in each child class, calling
`show()` displays the correct shape automatically.

### Square Class

The `Square` class inherits from `GeometricShape`.

**Attribute:**

-   `side`: The length of one side.

**Methods:**

-   `calculate_area()`: Returns `side ** 2`.
-   `calculate_perimeter()`: Returns `4 * side`.
-   `draw()`: Prints a square pattern of stars.

### Rectangle Class

The `Rectangle` class inherits from `GeometricShape`.

**Attributes:**

-   `length`: The rectangle's length.
-   `width`: The rectangle's width.

**Methods:**

-   `calculate_area()`: Returns `length * width`.
-   `calculate_perimeter()`: Returns `2 * (length + width)`.
-   `draw()`: Prints rows and columns of stars based on the entered
    dimensions.

### Triangle Class

The `Triangle` class inherits from `GeometricShape`.

**Attributes:**

-   `base`: The length of the base.
-   `height`: The height used to calculate the area and draw the
    triangle.
-   `side1`: The length of the first remaining side.
-   `side2`: The length of the second remaining side.

**Methods:**

-   `calculate_area()`: Returns `(base * height) / 2`.
-   `calculate_perimeter()`: Returns `base + side1 + side2`.
-   `draw()`: Prints a simple triangle pattern using stars.

The program checks the triangle inequality before creating the object.
The sum of any two side lengths must be greater than the third side.

### Diamond Class

The `Diamond` class inherits from `GeometricShape`.

**Attributes:**

-   `diagonal1`: The first diagonal.
-   `diagonal2`: The second diagonal.
-   `side`: The length of one side.

**Methods:**

-   `calculate_area()`: Returns `(diagonal1 * diagonal2) / 2`.
-   `calculate_perimeter()`: Returns `4 * side`.
-   `draw()`: Prints the upper and lower portions of a diamond pattern.

For a valid rhombus, the diagonals bisect each other at right angles.
Therefore, the side length must satisfy the following relationship:

``` text
side² = (diagonal1 / 2)² + (diagonal2 / 2)²
```

The program calculates the expected side length from the diagonals and
uses `math.isclose()` to compare it with the side entered by the user.

### Octagon Class

The `Octagon` class inherits from `GeometricShape` and represents a
regular octagon.

**Attribute:**

-   `side`: The length of one side.

**Methods:**

-   `calculate_area()`: Calculates the area using the regular-octagon
    formula.
-   `calculate_perimeter()`: Returns `8 * side`.
-   `draw()`: Prints an approximate octagon pattern using stars and
    spaces.

## 6. Area and Perimeter Formulas

The application uses the following mathematical formulas:

  Shape             Area                            Perimeter
  ----------------- ------------------------------- ------------------------
  Square            `side²`                         `4 × side`
  Rectangle         `length × width`                `2 × (length + width)`
  Triangle          `(base × height) / 2`           `base + side1 + side2`
  Diamond           `(diagonal1 × diagonal2) / 2`   `4 × side`
  Regular Octagon   `2 × (1 + √2) × side²`          `8 × side`

All area and perimeter calculations use the original numerical values
entered by the user. The results are displayed with two digits after the
decimal point.

## 7. Input Handling and Validation

### Positive Number Input

The `get_positive_number(message)` function is responsible for receiving
numerical dimensions.

It uses a `while` loop to keep asking for input until a valid positive
number is entered.

-   `float()` converts the input to a numerical value.
-   A `ValueError` is caught if the input cannot be converted.
-   Zero and negative values are rejected.
-   A valid positive number is returned to the calling function.

### Triangle Validation

Before a `Triangle` object is created, the program checks all three
triangle inequality conditions:

``` text
side1 + side2 > base
side1 + base > side2
side2 + base > side1
```

If any condition is false, the program reports invalid triangle
dimensions and does not create the object.

### Diamond Validation

The program verifies that the entered side length is consistent with the
two diagonals:

``` text
expected_side = sqrt((diagonal1 / 2)² + (diagonal2 / 2)²)
```

It then compares `expected_side` with the entered side using
`math.isclose()`. This is useful when comparing floating-point numbers,
which may contain small representation differences.

## 8. Displaying Shapes in the Console

Each child class implements its own `draw()` method. These methods use
loops, spaces, and `*` characters to create a text-based representation
of the selected shape.

The `show()` method is implemented once in the parent class:

1.  It prints a heading.
2.  It calls `self.draw()`.
3.  It prints a closing separator.

This design avoids repeating the same display wrapper in every child
class. Python's method resolution and polymorphism ensure that the
`draw()` method belonging to the actual object is executed.

**Note:** Console drawings are approximate visual representations, not
precise geometric diagrams. The drawing methods convert dimensions to
integers to determine the number of rows and columns. Area and perimeter
calculations continue to use the original values.

## 9. Main Functions and Application Flow

### `create_shape()`

This function displays the menu and reads the user's selection. Based on
the selected option, it requests the required dimensions, performs the
relevant validation, and creates an object of the appropriate class.

It returns:

-   A shape object when the input is valid.
-   `None` when the selection or dimensions are invalid.
-   The string `"EXIT"` when the user selects option `0`.

### `display_results(shape)`

This function receives a shape object and:

1.  Calls `shape.show()` to display the shape.
2.  Calls `shape.calculate_area()` to calculate the area.
3.  Calls `shape.calculate_perimeter()` to calculate the perimeter.
4.  Prints both results with two decimal places.

The function does not need to know which specific shape it receives. All
child classes provide the same method interface.

### `main()`

The `main()` function contains the main application loop.

-   It repeatedly calls `create_shape()`.
-   It exits when the returned value is `"EXIT"`.
-   It starts another menu iteration when the returned value is `None`.
-   Otherwise, it passes the created object to `display_results()`.

The following condition starts the application when the file is executed
directly:

``` python
if __name__ == "__main__":
    main()
```

## 10. Python Concepts Used

  -----------------------------------------------------------------------
  Concept                     Description
  --------------------------- -------------------------------------------
  Classes and Objects         Represent geometric shapes and their data.

  Inheritance                 Each shape class inherits from
                              `GeometricShape`.

  Abstract Base Class         `ABC` defines a common interface for all
                              shapes.

  Abstract Methods            Require child classes to implement
                              calculation and drawing methods.

  Polymorphism                The same method calls work with different
                              shape objects.

  Method Overriding           Each child class provides its own
                              implementation of `draw()` and the
                              calculation methods.

  Encapsulation               Each object stores the dimensions
                              associated with its shape.

  Functions                   Separate input, object creation, result
                              display, and application control.

  While Loop                  Repeats input validation and the main menu.

  For Loop                    Generates the rows and columns used to draw
                              shapes.

  If-Elif-Else                Handles menu selections and validation
                              conditions.

  Try-Except                  Handles invalid numerical input.

  `math` Module               Provides square root and other mathematical
                              functionality.

  `math.isclose()`            Compares floating-point values with a
                              tolerance.

  F-Strings                   Formats the displayed calculation results.
  -----------------------------------------------------------------------

## 11. Example Execution

The following example demonstrates selecting a diamond with diagonals of
8 and 6 and a side length of 5:

``` text
========== GEOMETRIC SHAPES ==========
1. Square
2. Rectangle
3. Triangle
4. Diamond
5. Octagon
0. Exit

Select a shape: 4

Enter first diagonal: 8
Enter second diagonal: 6
Enter diamond side: 5

========== SHAPE ==========

       *
     * * *
   * * * * *
 * * * * * * *
   * * * * *
     * * *
       *

===========================

========== CALCULATIONS ==========
Area      : 24.00
Perimeter : 20.00
==================================
```

The expected calculations are:

-   Area: `(8 × 6) / 2 = 24`
-   Perimeter: `4 × 5 = 20`

## 12. Testing Examples

The following values can be used to test the calculations:

  ----------------------------------------------------------------------------
  Shape       Input Values            Expected Area         Expected Perimeter
  ----------- ----------------- ------------------- --------------------------
  Square      Side = 5                        25.00                      20.00

  Rectangle   Length = 6, Width               18.00                      18.00
              = 3                                   

  Triangle    Base = 6, Height                12.00                      16.00
              = 4, Side 1 = 5,                      
              Side 2 = 5                            

  Diamond     Diagonal 1 = 8,                 24.00                      20.00
              Diagonal 2 = 6,                       
              Side = 5                              

  Regular     Side = 2                        19.31                      16.00
  Octagon                                           
  ----------------------------------------------------------------------------

Additional tests should include:

-   Entering text instead of a number.
-   Entering zero or a negative dimension.
-   Selecting an option that is not in the menu.
-   Entering triangle sides that violate the triangle inequality.
-   Entering a diamond side length that does not match its diagonals.
-   Selecting option `0` to exit the application.

## 13. Limitations

-   Shape drawings are approximate and depend on console character
    spacing.
-   Drawing dimensions are converted to integers, so fractional
    dimensions do not affect the drawing at full precision.
-   The triangle validation checks the three side lengths, but it does
    not verify that the entered height is consistent with those side
    lengths and the base.
-   The octagon drawing is a simplified text pattern; the area and
    perimeter formulas, however, are for a regular octagon.
-   The program does not impose a maximum dimension, so very large
    values can produce large console drawings.
-   Shape attributes are public and can be modified directly.

## 14. Possible Improvements

Future versions could include:

-   More precise console drawing algorithms.
-   A graphical user interface using a library such as `turtle` or
    `tkinter`.
-   A maximum allowed dimension to prevent excessively large drawings.
-   Additional validation to ensure that a triangle's height is
    consistent with its three side lengths.
-   Automated unit tests for every shape class.
-   Saving calculation results to a file.
-   Support for additional geometric shapes, such as a trapezoid or
    parallelogram.
-   Improved formatting and localization of menu messages.

## 15. Project Information

**Project Name:** Geometric Shapes

**Programming Language:** Python

**Programming Paradigm:** Object-Oriented Programming (OOP)

**Application Type:** Command-Line Application

**Supported Shapes:** Square, Rectangle, Triangle, Diamond, Regular
Octagon

**Standard Library Modules:** `math`, `abc`

**Third-Party Dependencies:** None

**Purpose:** Educational Project

**Main Learning Objectives:** Classes, objects, inheritance,
abstraction, polymorphism, method overriding, input validation, and
mathematical calculations.
