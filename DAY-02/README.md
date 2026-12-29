# Day 02 — Variables and Constants

## Code & Query | 30 Days of Python × SQL

**Track:** Python  
**Day:** 02/30  
**Author:** Harsha Vardhan Yelamanchili  
**Language:** Python 3  

---

## 1. Learning Objectives

- Understand variables and how values are assigned to them.
- Follow meaningful variable naming conventions.
- Store and display information using variables.
- Swap two values with and without a temporary variable.
- Perform arithmetic operations on stored values.
- Assign multiple values in a single statement.
- Understand the convention for naming constants.

---

## 2. Introduction to Variables and Constants

A variable is a name that refers to a value in a program. Python does not require an explicit data type declaration when assigning a value.

```python
name = "Harsha"
age = 22
department = "ECE"
```

The assignment operator `=` binds each name to its corresponding value.

### Variable Naming Rules

- A variable name may contain letters, digits and underscores.
- It must not begin with a digit.
- It cannot be a Python keyword.
- Variable names are case-sensitive.
- Use descriptive names and lowercase words separated by underscores.

### Constants

Python has no built-in enforcement of constant values for ordinary variables. By convention, names intended to remain unchanged are written in uppercase.

```python
MAX_MARKS = 100
PI = 3.14159
```

---

## 3. Program 01 — Store and Display Personal Information

**Filename:** [01_storeinfo.py](01_storeinfo.py)

### Objective

Store personal information in separate variables and display it using Python.

### Source Code

```python
name = "Harsha Vardhan"
age = 22
qualification = "B.Tech ECE"
city = "Visakhapatnam"

print("Name:", name)
print("Age:", age)
print("Qualification:", qualification)
print("City:", city)
```

### Code Explanation

| Statement | Explanation |
|---|---|
| `name = "Harsha Vardhan"` | Assigns a string to the variable name. |
| `age = 22` | Assigns an integer to the variable age. |
| `qualification = "B.Tech ECE"` | Stores the example qualification as text. |
| `city = "Visakhapatnam"` | Stores the example city as text. |
| `print("Name:", name)` | Displays the label and the value of name. |
| `print("Age:", age)` | Displays the label and the value of age. |
| `print("Qualification:", qualification)` | Displays the label and the value of qualification. |
| `print("City:", city)` | Displays the label and the value of city. |

### Execution Process

1. Create four variables by assigning values to them.
2. Retrieve each stored value by its variable name.
3. Display each label and its value on a separate line.

### Expected Output

```text
Name: Harsha Vardhan
Age: 22
Qualification: B.Tech ECE
City: Visakhapatnam
```

### Real-World Application

Storing and displaying student profiles, registration information and employee details.

### Key Takeaway

Variables allow values to be stored and reused, instead of repeatedly writing literal values throughout a program.

---

## 4. Program 02 — Swap Two Variables Using a Temporary Variable

**Filename:** [02_swap_with_temp.py](02_swap_with_temp.py)

### Objective

Exchange the values of two variables using a third variable.

### Source Code

```python
a = 10
b = 20

print("Before swapping:", a, b)

temp = a
a = b
b = temp

print("After swapping:", a, b)
```

### Code Explanation

| Statement | Explanation |
|---|---|
| `a = 10` | Assigns 10 to a. |
| `b = 20` | Assigns 20 to b. |
| `print("Before swapping:", a, b)` | Displays both original values. |
| `temp = a` | Saves the original value of a in a temporary variable. |
| `a = b` | Assigns the value of b to a. |
| `b = temp` | Assigns the saved original value of a to b. |
| Final print statement | Displays the exchanged values. |

### Execution Process

| Step | a | b | temp |
|---|---:|---:|---:|
| Initial assignment | 10 | 20 | — |
| temp = a | 10 | 20 | 10 |
| a = b | 20 | 20 | 10 |
| b = temp | 20 | 10 | 10 |

### Expected Output

```text
Before swapping: 10 20
After swapping: 20 10
```

### Real-World Application

Exchanging values during sorting, rearranging data and updating positions.

### Key Takeaway

A temporary variable preserves a value before another assignment overwrites the original variable.

---

## 5. Program 03 — Swap Two Variables Without a Temporary Variable

**Filename:** [03_swap_without_temp.py](03_swap_without_temp.py)

### Objective

Swap two variable values using Python's multiple assignment and unpacking.

### Source Code

```python
a = 10
b = 20

print("Before swapping:", a, b)

a, b = b, a

print("After swapping:", a, b)
```

### Code Explanation

| Statement | Explanation |
|---|---|
| `a = 10` | Assigns an initial value to a. |
| `b = 20` | Assigns an initial value to b. |
| First print statement | Displays values before swapping. |
| `a, b = b, a` | Evaluates the right-hand values first and unpacks them into the two variables. |
| Final print statement | Displays values after swapping. |

### Execution Process

1. Evaluate the right-hand side as the values 20 and 10.
2. Assign 20 to a and 10 to b.
3. Display the swapped values.

### Expected Output

```text
Before swapping: 10 20
After swapping: 20 10
```

### Important Observation

Writing `a = b` followed by `b = a` would not swap the values correctly because the original value of a would be lost.

### Real-World Application

Exchanging positions or values in a concise and readable manner.

### Key Takeaway

Python supports swapping with a single multiple-assignment statement without explicitly naming a temporary variable.

---

## 6. Program 04 — Sum of Two Stored Numbers

**Filename:** [04_sum_of_numbers.py](04_sum_of_numbers.py)

### Objective

Perform addition using values stored in variables.

### Source Code

```python
num1 = 25
num2 = 35
result = num1 + num2

print("First number:", num1)
print("Second number:", num2)
print("Sum:", result)
```

### Code Explanation

| Statement | Explanation |
|---|---|
| `num1 = 25` | Stores the first integer. |
| `num2 = 35` | Stores the second integer. |
| `num1 + num2` | Adds the two stored integers. |
| `result = num1 + num2` | Assigns the result of the addition to result. |
| First and second print statements | Display the two input values. |
| `print("Sum:", result)` | Displays the calculated result. |

### Execution Process

1. Store the two integers.
2. Evaluate 25 + 35.
3. Assign the resulting value, 60, to result.
4. Display the inputs and result.

### Expected Output

```text
First number: 25
Second number: 35
Sum: 60
```

### Real-World Application

Calculating totals, marks, expenses, quantities and simple engineering measurements.

### Key Takeaway

Variables can hold both original values and the results of calculations.

---

## 7. Program 05 — Multiple Assignment

**Filename:** [05_multiple_assignment.py](05_multiple_assignment.py)

### Objective

Assign multiple values to different variables using a single assignment statement.

### Source Code

```python
name, age, department = "Harsha", 22, "ECE"

print("Name:", name)
print("Age:", age)
print("Department:", department)
```

### Code Explanation

| Component | Explanation |
|---|---|
| `name, age, department` | Three variable names on the left-hand side. |
| `"Harsha", 22, "ECE"` | Three corresponding values on the right-hand side. |
| Multiple assignment | Unpacks the values into the variable names in order. |
| `print("Name:", name)` | Displays the assigned name. |
| `print("Age:", age)` | Displays the assigned age. |
| `print("Department:", department)` | Displays the assigned department. |

### Execution Process

1. Evaluate the three right-hand values.
2. Assign Harsha to name, 22 to age and ECE to department.
3. Display the stored values in the terminal.

### Expected Output

```text
Name: Harsha
Age: 22
Department: ECE
```

### Important Observation

Program 01 and Program 05 both store personal information, but their assignment styles are different: Program 01 uses separate assignments, whereas Program 05 uses one multiple-assignment statement.

### Real-World Application

Initializing related values together, including coordinates, profile fields and configuration settings.

### Key Takeaway

Multiple assignment makes initialization concise when several values are related.

---

## 8. Python Concepts Covered

| Concept | Purpose | Example |
|---|---|---|
| Variable | Name referring to a value | `age = 22` |
| Assignment | Bind a name to a value | `a = 10` |
| String | Represent text | `"ECE"` |
| Integer | Represent whole numbers | `22` |
| Temporary variable | Preserve a value temporarily | `temp = a` |
| Multiple assignment | Assign several values | `x, y = 10, 20` |
| Addition | Calculate a numerical sum | `a + b` |
| Constant convention | Identify values intended not to change | `MAX_MARKS = 100` |

---

## 9. Execution Instructions

### Requirements

- Python 3
- Visual Studio Code
- Python extension for VS Code (for the editor run button)

### Method 1 — VS Code

1. Open the required Python file.
2. Save the program.
3. Click Run Python File.
4. Compare the terminal output with the expected output.

### Method 2 — Terminal

Open a terminal inside DAY-02 and execute:

```powershell
python 01_storeinfo.py
```

Replace the filename to run a different program.

---

## 10. Programs

| No. | Program | Concepts |
|---|---|---|
| 01 | [Personal Information](01_storeinfo.py) | Variables, Assignment |
| 02 | [Swap With Temporary Variable](02_swap_with_temp.py) | Assignment, Swapping |
| 03 | [Swap Without Temporary Variable](03_swap_without_temp.py) | Multiple Assignment |
| 04 | [Sum of Numbers](04_sum_of_numbers.py) | Addition, Variables |
| 05 | [Multiple Assignment](05_multiple_assignment.py) | Unpacking, Initialization |

---

## 11. Tools and Technologies

- Python 3
- Visual Studio Code
- Python Extension
- Git
- GitHub

---

## 12. Daily Learning Summary

Day 02 introduces the use of variables to store, manipulate and display information. It also demonstrates the importance of assignment order, temporary storage, arithmetic expressions and multiple assignment.

These concepts establish the foundation for understanding data types and type conversion.

## 13. Coming Up Next

**Day 03 — Data Types and Type Casting**

---

**Code & Query — 30 Days of Python × SQL**

**Learn · Implement · Share**

#CodeAndQuery30
