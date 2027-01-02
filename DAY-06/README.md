# CODE & QUERY | Day 06/30 — Python Conditional Statements

## Overview

Day 6 introduces decision-making: a program can execute different instructions depending on input and conditions.

## Concepts

- if, elif and else; nested conditions and indentation (four spaces)
- Comparison operators and Boolean expressions
- Logical and / or operators
- Modulus for divisibility
- Validation of ranges, equal values, menu choices and division by zero

## Program list

| No. | Filename | Task |
| --- | --- | --- |
| 01 | `01_positive_negative_zero.py` | Positive, Negative or Zero |
| 02 | `02_even_or_odd.py` | Even or Odd |
| 03 | `03_largest_of_two.py` | Largest of Two Numbers |
| 04 | `04_largest_of_three.py` | Largest of Three Numbers |
| 05 | `05_leap_year.py` | Leap Year Checker |
| 06 | `06_student_grades.py` | Student Grade Calculator |
| 07 | `07_menu_driven_calculator.py` | Menu-Driven Calculator |


## Conditional statement syntax

```python
if condition_1:
    # Execute when the first condition is true
    pass
elif condition_2:
    # Execute when the first condition is false and the second is true
    pass
else:
    # Execute when all earlier conditions are false
    pass
```

The colon starts an indented block; the branches are evaluated from top to bottom. In a single if/elif/else chain, only the first matching branch runs. The pass statements above are placeholders.

## 01 — Positive, Negative or Zero

```python
number = float(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")
```

### Explanation

The if condition checks whether the number is greater than zero. If it is false, elif checks whether the number is below zero. Otherwise, else executes for zero. Only one branch runs.

### Sample run

```text
Enter a number: 8
Positive number
```

### Additional test cases

| Input | Expected result |
| --- | --- |
| -3 | Negative number |
| 0 | Zero |

## 02 — Even or Odd

```python
number = int(input("Enter an integer: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")
```

### Explanation

The modulus operator (%) returns the remainder. An integer divisible by 2 has a remainder of zero. The comparison operator (==) checks whether that remainder is zero.

### Sample run

```text
Enter an integer: 8
Even number
```

### Additional test cases

| Input | Expected result |
| --- | --- |
| 7 | Odd number |
| -6 | Even number |
| 0 | Even number |

## 03 — Largest of Two Numbers

```python
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print("Largest number:", a)
elif b > a:
    print("Largest number:", b)
else:
    print("Both numbers are equal.")
```

### Explanation

The first two conditions compare the values in opposite directions. If neither is larger, the numbers are equal. Checking equality separately prevents misleading results when both values match.

### Sample run

```text
Enter first number: 25
Enter second number: 15
Largest number: 25.0
```

### Additional test cases

| Input | Expected result |
| --- | --- |
| 5, 10 | Largest number: 10.0 |
| 10, 10 | Both numbers are equal. |

## 04 — Largest of Three Numbers

```python
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print("Largest number:", largest)
```

### Explanation

The and operator combines comparisons. A value is a maximum if it is greater than or equal to both other values. Using >= handles equal maximum values correctly. The program prints the maximum value, not which variables share it.

### Sample run

```text
Enter first number: 12
Enter second number: 30
Enter third number: 20
Largest number: 30.0
```

### Additional test cases

| Input | Expected result |
| --- | --- |
| 30, 12, 20 | Largest number: 30.0 |
| 12, 20, 30 | Largest number: 30.0 |
| 30, 30, 30 | Largest number: 30.0 |
| -5, -1, -7 | Largest number: -1.0 |

## 05 — Leap Year Checker

```python
year = int(input("Enter a year: "))

if year <= 0:
    print("Enter a positive year.")
elif year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")
```

### Explanation

For the Gregorian calendar, years divisible by 400 are leap years. Other century years (divisible by 100) are not. Other years divisible by 4 are leap years. The order of comparisons matters: testing divisibility by 4 first would incorrectly classify 1900.

### Sample run

```text
Enter a year: 2028
Leap year
```

### Additional test cases

| Input | Expected result |
| --- | --- |
| 1900 | Not a leap year |
| 2000 | Leap year |
| 2027 | Not a leap year |
| 0 | Enter a positive year. |

## 06 — Student Grade Calculator

```python
percentage = float(input("Enter percentage (0-100): "))

if percentage < 0 or percentage > 100:
    print("Invalid percentage")
elif percentage >= 90:
    print("Grade: A+")
elif percentage >= 80:
    print("Grade: A")
elif percentage >= 70:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 50:
    print("Grade: D")
elif percentage >= 35:
    print("Grade: E")
else:
    print("Grade: Fail")
```

### Explanation

The first condition rejects percentages outside the valid range. The remaining conditions are checked from highest to lowest so only the first matching grade is selected. This uses an illustrative grading scale (not an official board or university grading policy). The Day 5 percentage program can supply the percentage.

### Sample run

```text
Enter percentage (0-100): 89
Grade: A
```

### Additional test cases

| Input | Expected result |
| --- | --- |
| 90 | Grade: A+ |
| 80 | Grade: A |
| 70 | Grade: B |
| 60 | Grade: C |
| 50 | Grade: D |
| 35 | Grade: E |
| 34.99 | Grade: Fail |
| 101 | Invalid percentage |
| -1 | Invalid percentage |
| 100 | Grade: A+ |

## 07 — Menu-Driven Calculator

```python
print("--- Calculator ---")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter your choice (1-4): ")

if choice == "1" or choice == "2" or choice == "3" or choice == "4":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif b == 0:
        print("Error: Cannot divide by zero.")
    else:
        print("Result:", a / b)
else:
    print("Invalid choice")
```

### Explanation

The menu lists four operations and input() returns the selected option as a string. The outer if checks whether the choice is valid before asking for operands. Nested if/elif/else selects the arithmetic operation. Division by zero is checked before division. This beginner version performs one calculation per run; loops can be introduced later.

### Sample run

```text
--- Calculator ---
1. Addition
2. Subtraction
3. Multiplication
4. Division
Enter your choice (1-4): 1
Enter first number: 12
Enter second number: 8
Result: 20.0
```

### Additional test cases

| Input | Expected result |
| --- | --- |
| 2, 12, 8 | Result: 4.0 |
| 3, 12, 8 | Result: 96.0 |
| 4, 12, 8 | Result: 1.5 |
| 4, 12, 0 | Error: Cannot divide by zero. |
| 9 | Invalid choice |


## Grade scale used in Program 6

| Percentage | Grade |
| --- | --- |
| 90–100 | A+ |
| 80 to below 90 | A |
| 70 to below 80 | B |
| 60 to below 70 | C |
| 50 to below 60 | D |
| 35 to below 50 | E |
| 0 to below 35 | Fail |

## How to run in VS Code

1. Open the Python repository and place these files in DAY-06.
2. Open a program and select Run Python File, or use a terminal in DAY-06:

   ```bash
   python 01_positive_negative_zero.py
   ```

3. Enter input in the terminal. Repeat with different inputs to test each branch.

All seven programs run independently with Python 3. They assume valid numeric input (ordinary finite numbers). Incorrect numeric text can still raise ValueError; exception handling comes later.

## Learning outcomes

I can use conditional statements to classify numbers, compare values, apply rules, validate ranges and build a menu-driven calculator.

---
Part of my 30-day multidisciplinary learning journey — **CODE & QUERY**.
