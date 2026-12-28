
# Day 01 — Introduction to Python

## Code & Query | 30 Days of Python × SQL

**Track:** Python  
**Day:** 01/30  
**Author:** Harsha Vardhan Yelamanchili  
**Language:** Python 3  

---

## 1. Learning Objectives

- Understand the fundamentals of Python.
- Execute a basic Python program.
- Display information using the print() function.
- Understand strings and string literals.
- Display multiple lines of text.
- Understand comments in Python.
- Create simple text patterns.

---

## 2. Introduction to Python

Python is a high-level, general-purpose programming language known for its readable syntax, simplicity and versatility.

### Applications of Python

- Automation and scripting
- Data analysis
- Web development
- Artificial intelligence
- Machine learning
- Software development
- Electronics and engineering applications

---

## 3. Program 01 — Hello, World!

**Filename:** [01_hello_world.py](01_hello_world.py)

### Objective

Write and execute a basic Python program that displays Hello, World! on the screen.

### Source Code

```python
print("Hello, World!")
```

### Code Explanation

| Component | Explanation |
|---|---|
| print() | A built-in Python function used to display information. |
| Parentheses () | Enclose the arguments passed to the function. |
| Double quotes | Represent the beginning and end of a string literal. |
| Hello, World! | The text passed to the print function. |

### Execution Process

1. Python reads the print statement.
2. The string is passed to the print function.
3. The function displays the text in the terminal.

### Expected Output

```text
Hello, World!
```

### Real-World Application

Displaying welcome messages, notifications and program status information.

### Key Takeaway

The print() function is used to display information on the screen.

---

## 4. Program 02 — Display Personal Information

**Filename:** [02_personal_information.py](02_personal_information.py)

### Objective

Display a person's name, age and educational background using Python.

### Source Code

```python
print("Name: Harsha Vardhan")
print("Age: 22")
print("Educational Background: ECE")
```

### Code Explanation

| Statement | Explanation |
|---|---|
| print("Name: Harsha Vardhan") | Displays the name. |
| print("Age: 22") | Displays the age as part of a string. |
| print("Educational Background: ECE") | Displays the educational background. |

### Execution Process

1. Python executes the first print statement.
2. The name is displayed.
3. Python executes the second statement.
4. The age is displayed on a new line.
5. Python executes the final statement.
6. The educational background is displayed.

### Expected Output

```text
Name: Harsha Vardhan
Age: 22
Educational Background: ECE
```

### Important Observation

Python executes these statements sequentially, from top to bottom.

By default, each print() statement ends with a newline character.

### Real-World Application

Displaying student profiles, employee information and registration details.

### Key Takeaway

Multiple print statements can display different pieces of information sequentially.

---

## 5. Program 03 — Display Multiple Lines

**Filename:** [03_multiple_lines.py](03_multiple_lines.py)

### Objective

Display multiple lines of text using Python's newline escape sequence.

### Source Code

```python
print("Code & Query\n30 Days of Python and SQL\nLearn. Implement. Share.")
```

### Code Explanation

| Component | Explanation |
|---|---|
| print() | Displays the specified text. |
| \n | Newline escape sequence. |
| Code & Query | Text displayed on the first line. |
| 30 Days of Python and SQL | Text displayed on the second line. |
| Learn. Implement. Share. | Text displayed on the third line. |

### Execution Process

1. Python reads the complete string.
2. The first newline escape sequence moves the output to the next line.
3. The second newline escape sequence creates another line break.
4. The print function displays the formatted text.

### Expected Output

```text
Code & Query
30 Days of Python and SQL
Learn. Implement. Share.
```

### Important Observation

The newline escape sequence allows multiple lines to be displayed using a single print statement.

### Real-World Application

Displaying formatted reports, user menus and transaction summaries.

### Key Takeaway

The \n escape sequence inserts a line break within a string.

---

## 6. Program 04 — Comments in Python

**Filename:** [04_comments.py](04_comments.py)

### Objective

Understand how comments are used to document and explain Python code.

### Source Code

```python
# This program displays a welcome message

# Display the series name
print("Welcome to Code & Query")

# Display today's learning topic
print("Introduction to Python")
```

### Code Explanation

| Component | Explanation |
|---|---|
| # | Indicates the beginning of a comment outside a string. |
| First comment | Describes the purpose of the program. |
| Second comment | Explains the following print statement. |
| First print statement | Displays the welcome message. |
| Third comment | Identifies the learning topic. |
| Second print statement | Displays the topic name. |

### Execution Process

1. Python encounters the comment lines.
2. The comments are ignored during execution.
3. Python executes the first print statement.
4. Python executes the second print statement.

### Expected Output

```text
Welcome to Code & Query
Introduction to Python
```

### Important Observation

Comments improve code readability without affecting program execution.

Python uses the # symbol for comments. For comments spanning several lines, use # at the beginning of each line.

Triple-quoted strings are string literals, not true multiline comments.

### Real-World Application

Documenting program logic, explaining complex operations and improving collaboration between developers.

### Key Takeaway

Comments help developers understand and maintain source code.

---

## 7. Program 05 — Display a Simple Text Pattern

**Filename:** [05_text_pattern.py](05_text_pattern.py)

### Objective

Create a simple star pattern using multiple print statements.

### Source Code

```python
print("*")
print("**")
print("***")
print("****")
print("*****")
```

### Code Explanation

| Statement | Explanation |
|---|---|
| print("*") | Displays one star. |
| print("**") | Displays two stars. |
| print("***") | Displays three stars. |
| print("****") | Displays four stars. |
| print("*****") | Displays five stars. |

### Execution Process

1. Python begins with the first print statement.
2. Each statement displays a string containing stars.
3. Every print statement ends with a newline.
4. The number of stars increases in each subsequent statement.
5. The final output forms a triangular pattern.

### Expected Output

```text
*
**
***
****
*****
```

### Important Observation

This pattern is created without variables, loops or conditional statements.

In future lessons, loops can be used to generate similar patterns more efficiently.

### Real-World Application

Creating console interfaces, decorative text, visual separators and formatted terminal output.

### Key Takeaway

Multiple print statements can be arranged to produce visual text patterns.

---

## 8. Python Concepts Covered

| Concept | Purpose | Example |
|---|---|---|
| print() | Display information | print("Hello") |
| String | Represent text | "Python" |
| Parentheses | Enclose function arguments | print() |
| Quotation Marks | Define string literals | "Hello" |
| Newline | Insert a line break | \n |
| Comment | Document the code | # Comment |
| Sequential Execution | Execute statements in order | Multiple print statements |

---

## 9. Execution Instructions

### Requirements

- Python 3
- Visual Studio Code
- Python extension for VS Code

### Method 1 — VS Code

1. Open the required Python file.
2. Save the program.
3. Click the Run Python File button.
4. Observe the output in the terminal.

### Method 2 — Terminal

Navigate to the DAY-01 folder and execute:

```bash
python 01_hello_world.py
```

Replace the filename with the program you want to execute.

---

## 10. Programs Completed

| No. | Program | Concepts |
|---|---|---|
| 01 | Hello, World! | Basic Syntax |
| 02 | Personal Information | Multiple Print Statements |
| 03 | Multiple Lines | Escape Sequences |
| 04 | Comments | Code Documentation |
| 05 | Text Pattern | Sequential Execution |

---

## 11. Tools and Technologies

- Python 3
- Visual Studio Code
- Python Extension
- Git
- GitHub

---

## 12. Daily Learning Summary

Day 01 focuses on understanding Python fundamentals, executing basic programs, displaying information, using comments and creating simple text patterns.

These concepts establish the foundation for learning variables, data types, operators and advanced programming concepts in the upcoming days.

---

## 13. Coming Up Next

**Day 02 — Variables and Constants**

- Creating variables
- Variable naming conventions
- Assigning values
- Reassigning variables
- Multiple assignments
- Constant naming conventions

---

**Code & Query — 30 Days of Python × SQL**

**Learn · Implement · Share**

#CodeAndQuery30
