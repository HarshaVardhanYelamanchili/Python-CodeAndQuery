# CODE & QUERY | Day 05/30 — Python Input and Output

## Overview

Day 5 focuses on accepting user input, processing information, and displaying results in a readable format. Unlike earlier exercises with predefined values, these programs are interactive.

## Topics covered

- The input() and print() functions
- Type conversion with int() and float()
- Arithmetic using user-provided values
- Formatted strings (f-strings)
- Decimal precision, alignment, and text formatting

## Programs

| No. | File | Purpose |
| --- | --- | --- |
| 01 | `01_user_information.py` | Accept and display personal information |
| 02 | `02_add_two_numbers.py` | Add two user-provided numbers |
| 03 | `03_student_percentage.py` | Calculate total marks and percentage |
| 04 | `04_distance_conversion.py` | Convert kilometres into metres |
| 05 | `05_billing_receipt.py` | Generate a formatted receipt |

## 01 — User Information

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))
qualification = input("Enter your qualification: ")

print("\n--- Personal Information ---")
print("Name:", name)
print("Age:", age)
print("Qualification:", qualification)
```

### Explanation

- `input()` displays a prompt and waits for the user to enter a value. It returns a string.
- `int(input(...))` converts the entered age into an integer.
- The variables store the values until they are displayed.
- `\n` creates a new line before the heading.

### Sample output

```text
Enter your name: Harsha
Enter your age: 22
Enter your qualification: B.Tech ECE

--- Personal Information ---
Name: Harsha
Age: 22
Qualification: B.Tech ECE
```

## 02 — Add Two Numbers

```python
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

result = num1 + num2

print("Sum:", result)
```

### Explanation

- The two input statements accept numbers from the user.
- `float()` converts numeric strings into floating-point values, allowing decimal inputs as well as whole numbers.
- The addition operator calculates their sum.
- The result is displayed using print().

Without converting the input, adding the strings "25" and "35" would produce "2535" instead of a numerical sum.

### Sample output

```text
Enter first number: 25
Enter second number: 35
Sum: 60.0
```

## 03 — Student Percentage

```python
english = float(input("Enter English marks: "))
maths = float(input("Enter Mathematics marks: "))
physics = float(input("Enter Physics marks: "))
chemistry = float(input("Enter Chemistry marks: "))
computer = float(input("Enter Computer Science marks: "))

total_marks = english + maths + physics + chemistry + computer
maximum_marks = 500

percentage = (total_marks / maximum_marks) * 100

print("\nTotal Marks:", total_marks)
print(f"Percentage: {percentage:.2f}%")
```

### Explanation

- Each input stores the marks for one subject.
- Adding the five marks gives the total obtained marks.
- Five subjects worth 100 marks each give a maximum of 500.
- Percentage = (obtained marks / maximum marks) × 100.
- The f-string inserts the percentage into a formatted message; `:.2f` displays two decimal places.

This beginner exercise assumes each subject is marked out of 100 and the user enters valid marks between 0 and 100.

### Sample output

```text
Enter English marks: 85
Enter Mathematics marks: 95
Enter Physics marks: 90
Enter Chemistry marks: 80
Enter Computer Science marks: 95

Total Marks: 445.0
Percentage: 89.00%
```

**Application:** Student result and academic performance calculators.

## 04 — Distance Conversion

```python
kilometres = float(input("Enter distance in kilometres: "))

metres = kilometres * 1000

print(f"{kilometres} kilometres = {metres} metres")
```

### Explanation

One kilometre is equal to 1,000 metres. Multiplying the entered distance by 1,000 converts it into metres. The f-string combines both variable values with descriptive labels.

### Sample output

```text
Enter distance in kilometres: 2.5
2.5 kilometres = 2500.0 metres
```

**Application:** Distance measurement, travel tools, and engineering calculations.

## 05 — Formatted Billing Receipt

```python
shop_name = input("Enter shop name: ")
product = input("Enter product name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per item: "))

total = quantity * price

print("\n" + "=" * 36)
print(f"{shop_name:^36}")
print("=" * 36)
print(f"{'Product:':<18}{product}")
print(f"{'Quantity:':<18}{quantity}")
print(f"{'Unit Price:':<18}Rs. {price:.2f}")
print("-" * 36)
print(f"{'Total Amount:':<18}Rs. {total:.2f}")
print("=" * 36)
print(f"{'Thank you for shopping!':^36}")
print("=" * 36)
```

### Explanation

- The program accepts a shop name, product, quantity, and unit price.
- Quantity is converted to an integer and price to a float.
- Quantity × unit price gives the total.
- `"=" * 36` repeats the character to build a border.
- `:^36` centres text within 36 characters.
- `:<18` left-aligns a label within an 18-character field.
- `:.2f` formats monetary values with two decimal places.

### Sample output

```text
Enter shop name: Harsha Electronics
Enter product name: LED
Enter quantity: 10
Enter price per item: 5

====================================
         Harsha Electronics
====================================
Product:          LED
Quantity:         10
Unit Price:       Rs. 5.00
------------------------------------
Total Amount:     Rs. 50.00
====================================
      Thank you for shopping!
====================================
```

**Application:** Simple retail billing and invoice generation. This is a learning example for one product; it does not include taxes, discounts, or production-grade currency handling.

## How to run

1. Open your Python repository in VS Code.
2. Navigate to the DAY-05 folder.
3. Open a Python program and select **Run Python File**, or use the terminal from the DAY-05 folder:

   ```bash
   python 01_user_information.py
   ```

4. Enter the requested values in the terminal and observe the output.

All five programs can run independently using Python 3 without external packages.

## Common errors and important notes

- input() returns text, so use int() or float() when you need numerical calculations.
- Invalid numeric input can raise ValueError.
- int() expects an integer string, while float() also accepts decimal strings.
- The examples assume valid input. Input validation and exception handling can be added in later lessons.
- F-string formatting changes the displayed representation, not the underlying value.

## Learning outcomes

By completing these programs, I practise collecting user information, converting input, performing calculations, and presenting results through formatted console output.

---

Part of my 30-day multidisciplinary learning journey — **CODE & QUERY**.
