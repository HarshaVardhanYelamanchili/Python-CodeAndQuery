# Day 03 — Data Types and Type Casting

## Code & Query | 30 Days of Python × SQL

**Track:** Python  
**Day:** 03/30  
**Author:** Harsha Vardhan Yelamanchili  
**Language:** Python 3  

---

## 1. Learning Objectives

- Identify the basic data types in Python.
- Inspect the type of a value using the type() function.
- Understand explicit type conversion.
- Convert strings into integers and integers into floating-point numbers.
- Apply arithmetic expressions to real-world conversion problems.
- Understand floor division and the modulus operator.

---

## 2. Introduction to Data Types and Type Casting

A data type describes the kind of value a program is working with. Python determines the type of an object at runtime, so variables do not require explicit type declarations.

| Data Type | Purpose | Example |
|---|---|---|
| str | Represent text | `"Harsha"` |
| int | Represent whole numbers | `22` |
| float | Represent floating-point numbers | `5.6` |
| bool | Represent a logical value | `True` |
| NoneType | Represent the absence of a value | `None` |

Python provides the built-in type() function to inspect the type of an object.

### Type Casting

Explicit type conversion (often called type casting) converts a compatible value to another type.

```python
number = "100"
converted_number = int(number)

print(converted_number)
```

Here, the original value is a string while the converted value is an integer. A conversion must receive a valid input; for example, int("hello") raises ValueError.

---

## 3. Program 01 — Identify Data Types

**Filename:** [01_identify_data_types.py](01_identify_data_types.py)

### Objective

Identify the data types of several values using Python's built-in type() function.

### Source Code

```python
name = "Harsha"
age = 22
height = 5.6
is_student = True
value = None

print("Name:", type(name))
print("Age:", type(age))
print("Height:", type(height))
print("Student status:", type(is_student))
print("Value:", type(value))
```

### Code Explanation

| Statement | Explanation |
|---|---|
| `name = "Harsha"` | Assigns a string to name. |
| `age = 22` | Assigns a whole number of type int. |
| `height = 5.6` | Assigns a floating-point value to height. This is an example numeric value. |
| `is_student = True` | Assigns a Boolean value. True and False are Python's two Boolean constants. |
| `value = None` | Assigns None, the object used to represent an absent value. |
| `type(name)` | Returns the type object for the value assigned to name. |
| `type(age)` | Returns int because age contains a whole-number value. |
| `type(height)` | Returns float because height contains a floating-point value. |
| `type(is_student)` | Returns bool because the value is True. |
| `type(value)` | Returns NoneType, the type of None. |
| `print()` | Displays each label and the corresponding type in the terminal. |

### Execution Process

1. Assign five values of different types.
2. Pass each value to type().
3. Display the returned type objects.

### Expected Output

```text
Name: <class 'str'>
Age: <class 'int'>
Height: <class 'float'>
Student status: <class 'bool'>
Value: <class 'NoneType'>
```

### Important Observation

Python is dynamically typed: types belong to objects rather than being permanently declared for variable names.

### Real-World Application

Inspecting imported data, validating input and diagnosing type-related programming errors.

### Key Takeaway

The type() function helps us understand the type of data before performing operations on it.

---

## 4. Program 02 — Convert a String into an Integer

**Filename:** [02_string_to_integer.py](02_string_to_integer.py)

### Objective

Convert a string containing a valid whole-number representation into an integer.

### Source Code

```python
number = "100"

converted_number = int(number)

print("Original value:", number)
print("Original type:", type(number))
print("Converted value:", converted_number)
print("Converted type:", type(converted_number))
```

### Code Explanation

| Statement | Explanation |
|---|---|
| `number = "100"` | Stores the text 100 as a string, because it is enclosed in quotation marks. |
| `int(number)` | Reads the numeric text and returns an integer value of 100. |
| `converted_number = int(number)` | Stores the converted integer in a new variable. |
| `type(number)` | Confirms that the original value remains a string. |
| `type(converted_number)` | Confirms that the new value is an integer. |
| Print statements | Display the original and converted values and their types. |

### Execution Process

1. Store the numeric string.
2. Pass the string to int().
3. Store the integer produced by the conversion.
4. Compare the original and converted data types.

### Expected Output

```text
Original value: 100
Original type: <class 'str'>
Converted value: 100
Converted type: <class 'int'>
```

### Important Observation

Although both values look like 100 when printed, their types differ. A string is text, while an integer supports numerical arithmetic.

int() can convert strings such as "100" and "-25", but not arbitrary text or decimal-formatted strings such as "10.5" directly.

### Real-World Application

Converting numeric input from text fields into numbers before performing calculations.

### Key Takeaway

int() converts compatible values into integers; it does not automatically change the original variable unless it is reassigned.

---

## 5. Program 03 — Convert an Integer into a Float

**Filename:** [03_integer_to_float.py](03_integer_to_float.py)

### Objective

Convert a whole number into a floating-point number using float().

### Source Code

```python
number = 25

converted_number = float(number)

print("Original value:", number)
print("Original type:", type(number))
print("Converted value:", converted_number)
print("Converted type:", type(converted_number))
```

### Code Explanation

| Statement | Explanation |
|---|---|
| `number = 25` | Assigns the integer 25 to number. |
| `float(number)` | Produces the floating-point representation of the number. |
| `converted_number = float(number)` | Stores the result, 25.0, in a new variable. |
| `type(number)` | Returns int for the original value. |
| `type(converted_number)` | Returns float for the converted value. |
| Print statements | Display both values and their types. |

### Execution Process

1. Store an integer.
2. Convert it using float().
3. Store the converted value separately.
4. Display and compare the two data types.

### Expected Output

```text
Original value: 25
Original type: <class 'int'>
Converted value: 25.0
Converted type: <class 'float'>
```

### Important Observation

The converted value has a different type even though its numerical value equals the original. Floating-point values can represent fractional quantities, subject to the precision limits of floating-point arithmetic.

### Real-World Application

Working with engineering measurements, averages, sensor readings and numerical calculations.

### Key Takeaway

float() converts compatible numeric values into floating-point numbers.

---

## 6. Program 04 — Celsius to Fahrenheit

**Filename:** [04_temperature_conversion.py](04_temperature_conversion.py)

### Objective

Convert a temperature expressed in degrees Celsius into degrees Fahrenheit.

### Formula

Fahrenheit = (Celsius × 9/5) + 32

### Source Code

```python
celsius = 37.0

fahrenheit = (celsius * 9 / 5) + 32

print("Temperature in Celsius:", celsius)
print("Temperature in Fahrenheit:", fahrenheit)
```

### Code Explanation

| Statement | Explanation |
|---|---|
| `celsius = 37.0` | Stores the example Celsius temperature as a float. |
| `celsius * 9` | Multiplies the temperature by 9. |
| `/ 5` | Divides the intermediate result by 5. |
| `(celsius * 9 / 5) + 32` | Applies the conversion formula. Parentheses group the multiplication and division. |
| `fahrenheit = ...` | Stores the calculated Fahrenheit temperature. |
| First print statement | Displays the original Celsius temperature. |
| Second print statement | Displays the converted Fahrenheit temperature. |

### Execution Process

| Step | Operation | Result |
|---|---|---:|
| 1 | Store Celsius | 37.0 |
| 2 | Multiply by 9 | 333.0 |
| 3 | Divide by 5 | 66.6 |
| 4 | Add 32 | 98.6 |

### Expected Output

```text
Temperature in Celsius: 37.0
Temperature in Fahrenheit: 98.6
```

The values represent 37.0 °C and 98.6 °F respectively.

### Real-World Application

Weather dashboards, environmental monitoring, laboratory calculations and temperature-sensor applications.

### Key Takeaway

Numeric variables and arithmetic expressions can implement a practical unit-conversion formula.

---

## 7. Program 05 — Convert Minutes into Hours and Minutes

**Filename:** [05_time_conversion.py](05_time_conversion.py)

### Objective

Express a total number of minutes as complete hours and remaining minutes.

### Source Code

```python
total_minutes = 135

hours = total_minutes // 60
minutes = total_minutes % 60

print("Total minutes:", total_minutes)
print("Hours:", hours)
print("Minutes:", minutes)
```

### Code Explanation

| Statement | Explanation |
|---|---|
| `total_minutes = 135` | Stores the original duration as an integer. |
| `total_minutes // 60` | Performs floor division. For this non-negative duration, it calculates the number of complete hours. |
| `hours = total_minutes // 60` | Stores the number of complete hours. |
| `total_minutes % 60` | Calculates the remainder after division by 60. |
| `minutes = total_minutes % 60` | Stores the remaining minutes. |
| Print statements | Display the original duration, complete hours and remaining minutes. |

### Execution Process

1. Divide 135 by 60 using floor division: 135 // 60 = 2.
2. Calculate the remainder: 135 % 60 = 15.
3. Verify the result: 2 × 60 + 15 = 135.
4. Display the converted duration.

### Expected Output

```text
Total minutes: 135
Hours: 2
Minutes: 15
```

### Important Observation

For non-negative whole-minute durations, floor division gives the complete hours and modulus gives the leftover minutes.

### Real-World Application

Time trackers, attendance systems, scheduling applications and video-duration displays.

### Key Takeaway

Floor division and modulus can be used together to decompose a quantity into larger units and a remainder.

---

## 8. Python Concepts Covered

| Concept | Purpose | Example |
|---|---|---|
| str | Represent text | `"100"` |
| int | Represent whole numbers | `22` |
| float | Represent floating-point numbers | `37.0` |
| bool | Represent true or false | `True` |
| NoneType | Type of the None value | `None` |
| type() | Inspect an object's type | `type(22)` |
| int() | Convert a compatible value to integer | `int("100")` |
| float() | Convert a compatible value to float | `float(25)` |
| * and / | Multiply and divide | `37.0 * 9 / 5` |
| + | Add values | `66.6 + 32` |
| // | Floor division | `135 // 60` |
| % | Remainder | `135 % 60` |

---

## 9. Execution Instructions

### Requirements

- Python 3
- Visual Studio Code
- Python extension for VS Code, if using the editor's Python run button

### Method 1 — VS Code

1. Open the required Python file.
2. Save the program.
3. Click Run Python File.
4. Observe the output in the terminal.
5. Compare it with the expected output documented above.

### Method 2 — Terminal

Open the terminal inside DAY-03 and execute:

```powershell
python 01_identify_data_types.py
```

Replace the filename with the program you want to execute.

---

## 10. Programs

| No. | Program | Concepts |
|---|---|---|
| 01 | [Identify Data Types](01_identify_data_types.py) | Data Types, type() |
| 02 | [String to Integer](02_string_to_integer.py) | int(), Type Conversion |
| 03 | [Integer to Float](03_integer_to_float.py) | float(), Type Conversion |
| 04 | [Temperature Conversion](04_temperature_conversion.py) | Float, Arithmetic Expressions |
| 05 | [Time Conversion](05_time_conversion.py) | Floor Division, Modulus |

---

## 11. Tools and Technologies

- Python 3
- Visual Studio Code
- Python Extension
- Git
- GitHub

---

## 12. Daily Learning Summary

Day 03 introduces Python data types and explicit type conversion. The practical exercises demonstrate how selecting the correct type enables meaningful calculations and how simple arithmetic can solve everyday unit-conversion problems.

The source snippets are examples for the Day 03 exercises; the labels used in the terminal may differ slightly from a locally edited version.

## 13. Coming Up Next

**Day 04 — Operators**

Arithmetic, comparison, logical and bitwise operators.

---

**Code & Query — 30 Days of Python × SQL**

**Learn · Implement · Share**

#CodeAndQuery30
