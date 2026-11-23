# Console Calculator

## 1. Project Overview

The Console Calculator is a simple command-line application developed using Python. It allows users to perform basic mathematical calculations through an interactive menu.

The main purpose of this project is to practice fundamental Python programming concepts, including loops, conditional statements, dictionaries, functions, and exception handling.

## 2. Project Features

The calculator supports the following mathematical operations:

| Option | Operation      | Symbol |
| :----: | -------------- | :----: |
|   1    | Addition       |   +    |
|   2    | Subtraction    |   -    |
|   3    | Multiplication |   \*   |
|   4    | Division       |   /    |
|   5    | Power          |  \*\*  |
|   6    | Modulus        |   %    |
|   0    | Exit           |   -    |

Additional features:

- Interactive command-line menu.
- Continuous calculations without restarting the application.
- Input validation.
- Error handling for invalid numerical inputs.
- Prevention of division and modulus by zero.
- No external libraries or dependencies.

## 3. Requirements

- Python 3.10 or higher.
- A terminal or command-line interface.
- No third-party libraries required.

Python 3.10 is required because the application uses the `match-case` statement.

## 4. How to Run

1. Open a terminal.
2. Navigate to the Calculator project directory.
3. Execute the following command:

```bash
python calculator.py
```

4. Select an operation from the displayed menu.
5. Enter the two requested numbers.
6. View the calculation result.

To exit the application, select option `0`.

## 5. Program Structure

The application consists of the following main components:

### Operations Dictionary

A dictionary stores the available mathematical operations and their corresponding functions.

### Menu System

The menu displays the available operations and allows users to select one.

### Input Handling

The program receives two numerical inputs from the user and converts them into floating-point numbers using `float()`.

### Calculation Engine

The selected mathematical operation is executed using its corresponding function.

### Error Handling

The application handles common errors, including:

- Invalid numerical input.
- Division by zero.
- Modulus by zero.
- Invalid operation selection.

### Main Loop

A `while` loop keeps the application running until the user selects the exit option.

## 6. Python Concepts Used

The following Python concepts and features are implemented in this project:

| Concept          | Description                             |
| ---------------- | --------------------------------------- |
| Dictionary       | Stores mathematical operations.         |
| Lambda Functions | Defines short mathematical functions.   |
| While Loop       | Repeats the calculator menu.            |
| Match-Case       | Handles different operation selections. |
| Try-Except       | Handles input conversion errors.        |
| If-Else          | Validates mathematical operations.      |
| Break            | Exits the application.                  |
| Continue         | Skips the current loop iteration.       |

## 7. Example Execution

```text
========== CALCULATOR ==========
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Power (**)
6. Modulus (%)
0. Exit
================================

Select an operation: 1

Enter first number: 15
Enter second number: 5

Result: 20.0
```

## 8. Limitations

- Only two numbers can be used in each calculation.
- The calculator does not store calculation history.
- Advanced mathematical and scientific operations are not supported.
- The application operates entirely through the command line.

## 9. Possible Improvements

Future versions could include:

- Calculation history.
- Additional mathematical operations.
- Scientific calculator features.
- Support for complex numbers.
- A graphical user interface (GUI).

## 10. Project Information

**Project Name:** Console Calculator

**Programming Language:** Python

**Application Type:** Command-Line Application

**Dependencies:** None

**Python Version:** 3.10+

**Purpose:** Educational Project
