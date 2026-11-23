# Python Fundamentals – Basic Programming Exercises

## 1. Project Overview

This project consists of three independent Python programming exercises designed to practice fundamental programming concepts and problem-solving techniques.

Each exercise focuses on a specific programming topic, including conditional statements, nested loops, pattern printing, and while loops.

The main purpose of this project is to develop a better understanding of Python fundamentals through practical examples.

## 2. Project Exercises

### Exercise 1: Legal Age Checker

**Description:**

A simple program that asks the user to enter their age and determines whether they have reached the legal adult age.

**How It Works:**

1. Receives the user's age as an integer.
2. Checks whether the age is greater than or equal to 18.
3. Displays an appropriate message based on the condition.

**Programming Concepts Used:**

- User Input (`input()`)
- Type Conversion (`int()`)
- Conditional Statements (`if-else`)
- Comparison Operators (`>=`)

**Example Execution:**

```text
Enter your age: 20
You are legally an adult.
```

Another example:

```text
Enter your age: 16
You are not legally an adult yet.
```

---

### Exercise 2: Hollow Square Pattern

**Description:**

A program that draws a hollow square pattern using nested `for` loops.

The square consists of asterisks (`*`) along its borders, while its interior remains empty.

**How It Works:**

1. Uses two nested `for` loops to iterate through rows and columns.
2. Checks whether the current position belongs to the square's border.
3. Prints an asterisk if the position is on the border.
4. Prints an empty space for interior positions.
5. Moves to the next line after completing each row.

**Border Conditions:**

| Condition | Description  |
| --------- | ------------ |
| `i == 0`  | First row    |
| `i == 6`  | Last row     |
| `j == 0`  | First column |
| `j == 6`  | Last column  |

**Programming Concepts Used:**

- Nested `for` Loops
- Conditional Statements (`if-else`)
- Logical Operators (`or`)
- `range()` Function
- `print()` with `end` Parameter

**Example Output:**

```text
* * * * * * *
*           *
*           *
*           *
*           *
*           *
* * * * * * *
```

---

### Exercise 3: Even, Odd, and Prime Number Checker

**Description:**

A program that receives a positive integer from the user and identifies even, odd, and prime numbers within the range from 1 to the entered number.

It also identifies the number 1 separately because it is neither prime nor composite.

**How It Works:**

1. Receives an integer from the user.
2. Initializes a counter starting from 1.
3. Uses a `while` loop to iterate through numbers up to the user's input.
4. Checks whether the current number is equal to 1.
5. Determines whether the number is even or odd.
6. Uses another `while` loop to check whether the number has any divisors other than 1 and itself.
7. If no divisors are found, the number is identified as prime.
8. Continues until all numbers in the specified range have been checked.

**Prime Number Checking Logic:**

A Boolean variable named `prime` is initially set to `True`.

A second `while` loop checks potential divisors starting from 2.

If the current number is divisible by any of these values, `prime` becomes `False`, and the loop terminates using `break`.

If no divisor is found, the number is considered prime.

**Programming Concepts Used:**

- `while` Loops
- Nested `while` Loops
- Conditional Statements (`if-else`)
- Boolean Variables
- Modulus Operator (`%`)
- Comparison Operators
- `break` Statement
- Counter Variables

**Example Execution:**

```text
Enter a number: 10

1 is neither prime nor composite.
2 is even.
2 is prime.
3 is odd.
3 is prime.
4 is even.
5 is odd.
5 is prime.
6 is even.
7 is odd.
7 is prime.
8 is even.
9 is odd.
10 is even.
```

## 3. Requirements

- Python 3.x
- A terminal or command-line interface.
- No external libraries or third-party dependencies.

## 4. How to Run

Each exercise can be executed independently.

1. Open the project directory.
2. Run the Python file containing the exercises:

```bash
python main.py
```

3. Follow the instructions displayed in the terminal.

**Note:** Each exercise is currently written as a separate code section. To execute them independently, the desired section can be run separately.

## 5. Python Concepts Covered

This project demonstrates the following fundamental Python concepts:

| Concept              | Application                                |
| -------------------- | ------------------------------------------ |
| Variables            | Storing user input and intermediate values |
| `input()`            | Receiving information from the user        |
| `int()`              | Converting input into integers             |
| `if-else`            | Making decisions based on conditions       |
| Nested `for` Loops   | Drawing the hollow square                  |
| Nested `while` Loops | Checking prime numbers                     |
| Logical Operators    | Combining multiple conditions              |
| Modulus (`%`)        | Checking divisibility and parity           |
| Boolean Variables    | Tracking prime number status               |
| `break`              | Terminating a loop when a divisor is found |

## 6. Project Structure

```text
Python-Fundamentals/
│
├── main.py
└── DOCUMENTATION.md
```

## 7. Limitations

- The age checker does not validate negative or non-numeric input.
- The hollow square has a fixed size of 7 × 7.
- The number checker is designed for positive integer inputs.
- Prime number checking uses a basic divisor-search algorithm rather than an optimized algorithm.

## 8. Possible Improvements

Future improvements could include:

- Adding input validation.
- Allowing users to specify the square dimensions.
- Optimizing prime number detection.
- Separating each exercise into its own Python file.
- Adding more pattern-printing exercises.
- Supporting additional number classifications.

## 9. Project Information

**Project Name:** Python Fundamentals – Basic Programming Exercises

**Programming Language:** Python

**Application Type:** Console-Based Programs

**Dependencies:** None

**Purpose:** Educational / University Assignment
