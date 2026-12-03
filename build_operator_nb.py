import json
import uuid

def md_cell(source_text):
    return {
        "cell_type": "markdown",
        "id": uuid.uuid4().hex[:8],
        "metadata": {},
        "source": [line + "\n" for line in source_text.strip().split("\n")]
    }

def code_cell(source_text):
    return {
        "cell_type": "code",
        "execution_count": None,
        "id": uuid.uuid4().hex[:8],
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in source_text.strip().split("\n")]
    }

cells = []

# Title & Overview with Embedded Image
cells.append(md_cell("""# **Python Operators**

Operators are special symbols, characters, or keywords used to perform operations on values and variables (operands).

---

### **Visual Infographic Guide:**
<div align="center">
  <img src="python_operators.jpg" alt="Python Operators Overview Infographic" width="900"/>
</div>

---

### **Categories of Operators in Python:**
1. **Arithmetic Operators** (`+`, `-`, `*`, `/`, `//`, `%`, `**`)
2. **Comparison (Relational) Operators** (`==`, `!=`, `>`, `<`, `>=`, `<=`)
3. **Assignment Operators** (`=`, `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`)
4. **Logical Operators** (`and`, `or`, `not`)
5. **Membership Operators** (`in`, `not in`)
6. **Identity Operators** (`is`, `is not`)
7. **Bitwise Operators** (`&`, `|`, `^`, `~`, `<<`, `>>`)"""))

# 1. Arithmetic Operators
cells.append(md_cell("""## **1. Arithmetic Operators**

Arithmetic operators are used with numeric values to perform standard mathematical calculations.

| Operator | Name | Description / Logic | Example (`a = 15, b = 4`) | Result |
| :--- | :--- | :--- | :--- | :--- |
| `+` | **Addition** | Adds two operands | `15 + 4` | `19` |
| `-` | **Subtraction** | Subtracts right operand from left | `15 - 4` | `11` |
| `*` | **Multiplication** | Multiplies two operands | `15 * 4` | `60` |
| `/` | **Division** | Divides left by right (always returns a **float**) | `15 / 4` | `3.75` |
| `//` | **Floor Division** | Divides and rounds down to nearest whole number (truncates decimal) | `15 // 4` | `3` |
| `%` | **Modulus** | Returns the **remainder** of division | `15 % 4` | `3` |
| `**` | **Exponentiation** | Calculates power ($a^b$) | `15 ** 4` | `50625` |"""))

cells.append(code_cell("""# 1. Arithmetic Operators
a = 15
b = 4

print("Addition (a + b):", a + b)
print("Subtraction (a - b):", a - b)
print("Multiplication (a * b):", a * b)
print("True Division (a / b):", a / b)          # Always returns a float
print("Floor Division (a // b):", a // b)      # Discards decimal part
print("Modulus / Remainder (a % b):", a % b)   # Remainder when 15 is divided by 4
print("Exponentiation (a ** b):", a ** b)      # 15 raised to power 4"""))

# 2. Comparison Operators
cells.append(md_cell("""## **2. Comparison (Relational) Operators**

Comparison operators are used to compare two values or variables. 
The result of any comparison expression is always a **Boolean** (`True` or `False`).

| Operator | Name | Meaning / Condition | Example (`x = 10, y = 20`) | Output |
| :--- | :--- | :--- | :--- | :--- |
| `==` | **Equal to** | True if both operands are equal in value | `10 == 20` | `False` |
| `!=` | **Not equal to** | True if operands are not equal in value | `10 != 20` | `True` |
| `>` | **Greater than** | True if left operand is strictly greater | `10 > 20` | `False` |
| `<` | **Less than** | True if left operand is strictly smaller | `10 < 20` | `True` |
| `>=` | **Greater than or equal to** | True if left operand is greater than or equal to right | `10 >= 10` | `True` |
| `<=` | **Less than or equal to** | True if left operand is less than or equal to right | `10 <= 20` | `True` |"""))

cells.append(code_cell("""# 2. Comparison Operators
x = 10
y = 20

print("x == y  :", x == y)
print("x != y  :", x != y)
print("x > y   :", x > y)
print("x < y   :", x < y)
print("x >= 10 :", x >= 10)
print("y <= 15 :", y <= 15)"""))

# 3. Assignment Operators
cells.append(md_cell("""## **3. Assignment Operators**

Assignment operators are used to assign or update values of variables. 
Compound assignment operators perform an arithmetic computation and reassign the result to the variable in a single concise step.

| Operator | Example | Equivalent Expansion | Logic |
| :--- | :--- | :--- | :--- |
| `=` | `num = 10` | `num = 10` | Assigns right side value to `num` |
| `+=` | `num += 5` | `num = num + 5` | Adds 5 to `num` and updates it |
| `-=` | `num -= 3` | `num = num - 3` | Subtracts 3 from `num` and updates it |
| `*=` | `num *= 2` | `num = num * 2` | Multiplies `num` by 2 and updates it |
| `/=` | `num /= 4` | `num = num / 4` | Divides `num` by 4 and updates it (becomes float) |
| `//=` | `num //= 2` | `num = num // 2` | Floor divides `num` by 2 and updates it |
| `%=` | `num %= 3` | `num = num % 3` | Takes remainder of `num` divided by 3 |
| `**=` | `num **= 3` | `num = num ** 3` | Raises `num` to power 3 and updates it |"""))

cells.append(code_cell("""# 3. Assignment Operators
num = 10
print("Initial value of num:", num)

num += 5    # num = num + 5 -> 15
print("After num += 5 :", num)

num -= 3    # num = num - 3 -> 12
print("After num -= 3 :", num)

num *= 2    # num = num * 2 -> 24
print("After num *= 2 :", num)

num /= 4    # num = num / 4 -> 6.0
print("After num /= 4 :", num)

num //= 2   # num = num // 2 -> 3.0
print("After num //= 2:", num)

num **= 3   # num = num ** 3 -> 27.0
print("After num **= 3:", num)

num %= 4    # num = num % 4 -> 3.0
print("After num %= 4 :", num)"""))

# 4. Logical Operators
cells.append(md_cell("""## **4. Logical Operators**

Logical operators are used to combine conditional statements and evaluate complex conditions.

| Operator | Name | Logic Rule | Short-Circuit Evaluation |
| :--- | :--- | :--- | :--- |
| `and` | **Logical AND** | Returns `True` only if **both** operands/conditions are `True` | If first condition is `False`, Python stops and returns `False` immediately. |
| `or` | **Logical OR** | Returns `True` if **at least one** operand/condition is `True` | If first condition is `True`, Python stops and returns `True` immediately. |
| `not` | **Logical NOT** | Inverts the boolean result (`True` becomes `False`, `False` becomes `True`) | Reverses truth state. |"""))

cells.append(code_cell("""# 4. Logical Operators
age = 22
has_driving_license = True
has_traffic_violations = False

# Logical AND (both conditions must be True)
can_hire_vehicle = (age >= 18) and has_driving_license
print("Can hire vehicle (age >= 18 and has_driving_license):", can_hire_vehicle)

# Logical OR (at least one condition must be True)
eligible_for_student_or_senior = (age < 18) or (age >= 60)
print("Eligible for special concession:", eligible_for_student_or_senior)

# Logical NOT (inverts boolean result)
clean_record = not has_traffic_violations
print("Clean driving record (not has_traffic_violations):", clean_record)"""))

# 5. Membership Operators
cells.append(md_cell("""## **5. Membership Operators**

Membership operators are used to test whether a value or sequence is present within an iterable collection (such as a `string`, `list`, `tuple`, `dict`, or `set`).

| Operator | Description | Example | Result |
| :--- | :--- | :--- | :--- |
| `in` | Returns `True` if the item is present in the sequence | `'python' in ['python', 'java']` | `True` |
| `not in` | Returns `True` if the item is **not** present in the sequence | `'c++' not in ['python', 'java']` | `True` |"""))

cells.append(code_cell("""# 5. Membership Operators
fruits = ["apple", "banana", "cherry", "orange"]

# Checking membership in a List
print("'banana' in fruits    :", "banana" in fruits)
print("'mango' in fruits     :", "mango" in fruits)
print("'grape' not in fruits :", "grape" not in fruits)

# Checking membership in a String
quote = "Python is simple, readable, and powerful."
print("'readable' in quote   :", "readable" in quote)
print("'Java' not in quote   :", "Java" not in quote)

# Checking membership in a Dictionary (by default checks keys)
student_info = {"id": 101, "name": "Sagar", "course": "Data Analytics"}
print("'course' in student_info :", "course" in student_info)
print("'Sagar' in student_info  :", "Sagar" in student_info) # False (checks keys, not values)
print("'Sagar' in student_info.values() :", "Sagar" in student_info.values()) # True"""))

# 6. Identity Operators
cells.append(md_cell("""## **6. Identity Operators**

Identity operators compare the **memory locations (references)** of two objects using Python's internal `id()` address, rather than comparing their values.

| Operator | Description | Logic |
| :--- | :--- | :--- |
| `is` | Returns `True` if both variables reference the **exact same memory location** | `id(a) == id(b)` |
| `is not` | Returns `True` if variables reference **different memory locations** | `id(a) != id(b)` |

---

### **⚠️ Critical Difference Between `==` and `is`:**
- **`==` (Value Equality)**: Checks if the **contents / values** of two objects are equal.
- **`is` (Reference Equality)**: Checks if both variables point to the **same object in memory**."""))

cells.append(code_cell("""# 6. Identity Operators
list_a = [10, 20, 30]
list_b = [10, 20, 30]
list_c = list_a  # list_c references the exact same object as list_a

# Comparing with == (Value equality)
print("list_a == list_b :", list_a == list_b)  # True: both have identical contents

# Comparing with 'is' (Memory reference equality)
print("list_a is list_b :", list_a is list_b)  # False: separate objects created in memory
print("list_a is list_c :", list_a is list_c)  # True: both point to the same memory location
print("list_a is not list_b :", list_a is not list_b) # True

# Verifying memory addresses with id()
print("Memory ID of list_a:", id(list_a))
print("Memory ID of list_b:", id(list_b))
print("Memory ID of list_c:", id(list_c))"""))

# 7. Bitwise Operators
cells.append(md_cell(r"""## **7. Bitwise Operators**

Bitwise operators perform calculations directly on numbers at the **binary bit level** (0s and 1s).

| Operator | Name | Logic | Example (`p = 5 (0101), q = 3 (0011)`) | Result |
| :--- | :--- | :--- | :--- | :--- |
| `&` | **Bitwise AND** | Bit is `1` if **both** bits are 1 | `5 & 3` (`0101 & 0011 -> 0001`) | `1` |
| `\|` | **Bitwise OR** | Bit is `1` if **either** bit is 1 | `5 \| 3` (`0101 \| 0011 -> 0111`) | `7` |
| `^` | **Bitwise XOR** | Bit is `1` if **only one** bit is 1 (different bits) | `5 ^ 3` (`0101 ^ 0011 -> 0110`) | `6` |
| `~` | **Bitwise NOT** | Inverts all bits (`~x = -(x + 1)`) | `~5` | `-6` |
| `<<` | **Left Shift** | Shifts bits to the left, fills with 0 (`p * 2^n`) | `5 << 1` (`5 * 2 = 10`) | `10` |
| `>>` | **Right Shift** | Shifts bits to the right (`p // 2^n`) | `5 >> 1` (`5 // 2 = 2`) | `2` |"""))

cells.append(code_cell("""# 7. Bitwise Operators
p = 5  # Binary: 0101
q = 3  # Binary: 0011

print(f"p = {p} (Binary: {bin(p)})")
print(f"q = {q} (Binary: {bin(q)})")
print("-" * 35)

print("p & q (Bitwise AND):", p & q, f"(Binary: {bin(p & q)})")
print("p | q (Bitwise OR) :", p | q, f"(Binary: {bin(p | q)})")
print("p ^ q (Bitwise XOR):", p ^ q, f"(Binary: {bin(p ^ q)})")
print("~p    (Bitwise NOT):", ~p)
print("p << 1 (Left Shift) :", p << 1)
print("p >> 1 (Right Shift):", p >> 1)"""))

# 8. Operator Precedence Table
cells.append(md_cell("""## **8. Operator Precedence (Order of Operations)**

When an expression contains multiple operators, Python executes them in order of priority (highest to lowest):

| Priority | Operator Type | Symbols |
| :--- | :--- | :--- |
| **1 (Highest)** | Parentheses | `()` |
| **2** | Exponentiation | `**` |
| **3** | Unary plus, minus, bitwise NOT | `+x`, `-x`, `~x` |
| **4** | Multiplication, Division, Floor Div, Modulus | `*`, `/`, `//`, `%` |
| **5** | Addition, Subtraction | `+`, `-` |
| **6** | Bitwise Shifts | `<<`, `>>` |
| **7** | Bitwise AND | `&` |
| **8** | Bitwise XOR & OR | `^`, `\|` |
| **9** | Comparison, Identity, Membership | `==`, `!=`, `<`, `<=`, `>`, `>=`, `is`, `is not`, `in`, `not in` |
| **10** | Logical NOT | `not` |
| **11** | Logical AND | `and` |
| **12 (Lowest)** | Logical OR | `or` |
| **13** | Assignment Operators | `=`, `+=`, `-=`, etc. |

---
*Created for Python Practice & Study — Imarticus Learning*"""))

# Save Notebook
notebook = {
    "cells": cells,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "codemirror_mode": {
                "name": "ipython",
                "version": 3
            },
            "file_extension": ".py",
            "mimetype": "text/x-python",
            "name": "python",
            "nbconvert_exporter": "python",
            "pygments_lexer": "ipython3",
            "version": "3.14.5"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 5
}

output_path = r"c:\Users\sagar\OneDrive\Desktop\python_practise_imarticus\operator.ipynb"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)

print(f"Successfully generated {output_path} with {len(cells)} cells.")
