import json
import uuid
import sys
import io
import contextlib

def md_cell(source_text):
    return {
        "cell_type": "markdown",
        "id": uuid.uuid4().hex[:8],
        "metadata": {},
        "source": [line + "\n" for line in source_text.strip().split("\n")]
    }

execution_counter = 1

def code_cell(source_text, execute=True):
    global execution_counter
    cell_id = uuid.uuid4().hex[:8]
    outputs = []
    exec_count = None

    if execute:
        stdout_capture = io.StringIO()
        stderr_capture = io.StringIO()
        try:
            with contextlib.redirect_stdout(stdout_capture), contextlib.redirect_stderr(stderr_capture):
                exec(source_text, globals())
            
            output_text = stdout_capture.getvalue()
            if output_text:
                outputs.append({
                    "name": "stdout",
                    "output_type": "stream",
                    "text": [line + "\n" for line in output_text.rstrip().split("\n")]
                })
            exec_count = execution_counter
            execution_counter += 1
        except Exception as e:
            err_msg = f"{type(e).__name__}: {e}\n"
            outputs.append({
                "name": "stderr",
                "output_type": "stream",
                "text": [err_msg]
            })
            exec_count = execution_counter
            execution_counter += 1

    return {
        "cell_type": "code",
        "execution_count": exec_count,
        "id": cell_id,
        "metadata": {},
        "outputs": outputs,
        "source": [line + "\n" for line in source_text.strip().split("\n")]
    }

cells = []

# ==============================================================================
# SECTION 1: TITLE & VISUAL INFOGRAPHIC
# ==============================================================================
cells.append(md_cell("""# **Python Functions: The Complete Visual & Practical Mastery Guide**

Welcome to the comprehensive, easy-to-learn guide on **Python Functions**! Whether you are writing your first script or architecting complex systems, functions are the most important fundamental building block in programming.

---

### **What is a Function?**
A **function** is a self-contained, reusable block of organized code designed to perform a single, specific task. 
Instead of writing the same lines of code repeatedly, you package them into a function, give it a name, and "call" (execute) it whenever needed.

### **Core Principles of Functions (Why We Use Them):**
1. **DRY Principle (Don't Repeat Yourself)**: Eliminate duplicate code and minimize errors.
2. **Modularity**: Break down complex problems into small, manageable, and testable sub-problems.
3. **Reusability**: Write code once and reuse it across multiple scripts, notebooks, or applications.
4. **Abstraction**: Hide complex internal implementation details and provide a clean, simple interface.
5. **Maintainability & Readability**: If a calculation logic changes, you update it in **one** place instead of searching through thousands of lines.

---

### **Visual Infographic Reference:**
<div align="center">
  <img src="python_functions.jpg" alt="Python Functions Visual Reference Guide" width="950"/>
</div>

---

### **Roadmap: What We Will Cover in this Masterclass:**
1. **Part 1: Built-in Functions** — Preloaded tools in Python (`print`, `len`, `type`, `range`, `zip`, `enumerate`, `sorted`, etc.).
2. **Part 2: Library & Module Functions** — Using Python's standard library (`math`, `random`, `datetime`, `statistics`).
3. **Part 3: User-Defined Functions (`def`)** — Syntax, parameters, arguments, return values, `*args`, `**kwargs`, default values.
4. **Part 4: Variable Scope & The LEGB Rule** — Local, Enclosing, Global, Built-in scopes, `global` and `nonlocal` keywords.
5. **Part 5: Recursive Functions** — Functions that call themselves, base cases, call stack mechanics, factorial, Fibonacci, and digit sums.
6. **Part 6: Lambda (Anonymous) Functions** — Quick one-liners, using `lambda` with `map()`, `filter()`, `reduce()`, and custom sorting keys.
7. **Part 7: Advanced Superpowers (Bonus)** — Higher-Order Functions, Closures, Decorators (`@`), and Generators (`yield`).
8. **Part 8: Common Pitfalls & Best Practices** — Mutable default traps, missing return statements, namespace shadowing.
9. **Part 9: Real-World Hands-on Projects** — Practical real-world challenges with complete solutions.
10. **Part 10: Quick Reference Summary & Cheat Sheet** — A high-density reference table for fast revision."""))

# ==============================================================================
# SECTION 2: BUILT-IN FUNCTIONS
# ==============================================================================
cells.append(md_cell("""---
## **Part 1: Built-in Functions in Python**

### **What Are Built-in Functions?**
Python comes with **over 68 built-in functions** automatically loaded into memory the moment you start Python. 
You **never** have to `import` anything to use them — they are always ready at your fingertips!

```
                  ┌────────────────────────┐
                  │   Built-in Functions   │
                  │   (Always Available)   │
                  └───────────┬────────────┘
         ┌────────────────────┼────────────────────┐
         ▼                    ▼                    ▼
   [I/O & Inspection]     [Numeric & Math]     [Collections & Iteration]
   print(), input(),      abs(), round(),       len(), range(), sum(),
   type(), id(), help()   min(), max(), pow()   sorted(), zip(), enumerate()
```

Let's explore the most essential built-in functions categorized by their purpose."""))

cells.append(md_cell("""### **1.1 Input / Output & Inspection Functions**
* **`print(*objects, sep=' ', end='\\n')`**: Outputs values to the console.
* **`type(object)`**: Returns the data type class of an object.
* **`id(object)`**: Returns the unique memory address identity of an object.
* **`len(sequence)`**: Returns the number of items in a sequence (string, list, tuple, dict, set).
* **`isinstance(obj, class_or_tuple)`**: Checks if an object is an instance of a specified type."""))

cells.append(code_cell("""# 1.1 Exploring I/O and Inspection Built-in Functions
student_name = "Aarav Sharma"
scores = [88, 92, 79, 95, 84]

print("--- 1. print() with custom separator and ending ---")
print("Student", student_name, "Scores:", scores, sep=" | ")

print()
print("--- 2. type() and isinstance() ---")
print(f"Data type of student_name: {type(student_name)}")
print(f"Is scores a list? {isinstance(scores, list)}")
print(f"Is student_name an int or float? {isinstance(student_name, (int, float))}")

print()
print("--- 3. len() and id() ---")
print(f"Total number of scores recorded: {len(scores)}")
print(f"Memory Address ID of scores list : {id(scores)}")"""))

cells.append(md_cell("""### **1.2 Mathematical & Numeric Built-in Functions**
* **`abs(x)`**: Returns the absolute (non-negative) value of a number.
* **`round(number, ndigits)`**: Rounds a float to a given precision.
* **`min(*args)` / `max(*args)`**: Returns the smallest or largest item.
* **`sum(iterable, start=0)`**: Adds all items in an iterable.
* **`pow(base, exp, mod=None)`**: Computes base raised to power exp (optionally modulo mod).
* **`divmod(a, b)`**: Returns a tuple `(quotient, remainder)` in a single operation."""))

cells.append(code_cell("""# 1.2 Mathematical Built-in Functions
temperatures = [-4.5, 12.0, 28.5, -1.2, 36.8, 19.4]
account_balance = -1540.75

print(f"Original Balance: {account_balance}")
print(f"Absolute Debt (abs)   : {abs(account_balance)}")

print()
print(f"Minimum Temp : {min(temperatures)}°C")
print(f"Maximum Temp : {max(temperatures)}°C")
print(f"Total Sum    : {sum(temperatures):.2f}")
print(f"Average Temp : {round(sum(temperatures) / len(temperatures), 2)}°C")

total_seconds = 3725
minutes, seconds = divmod(total_seconds, 60)
hours, minutes = divmod(minutes, 60)
print()
print(f"{total_seconds} seconds = {hours}h {minutes}m {seconds}s (via divmod)")

print(f"pow(7, 3) = {pow(7, 3)} | pow(7, 3, 5) = {pow(7, 3, 5)}")"""))

cells.append(md_cell("""### **1.3 Sequence & Iteration Built-in Functions**
* **`range(start, stop, step)`**: Generates an arithmetic sequence of integers on-demand.
* **`sorted(iterable, key=None, reverse=False)`**: Returns a new sorted list from any iterable.
* **`reversed(seq)`**: Returns an iterator that accesses a sequence in reverse order.
* **`enumerate(iterable, start=0)`**: Returns pairs of `(index, item)`.
* **`zip(*iterables)`**: Pairs elements from multiple iterables index by index.
* **`all(iterable)` / `any(iterable)`**: Checks if all or any items in an iterable evaluate to `True`."""))

cells.append(code_cell("""# 1.3 Iteration and Sequence Helpers
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]
prices = [75000, 1200, 2500, 18500, 3200]
in_stock = [True, True, True, False, True]

print("--- enumerate(): Clean indexing ---")
for idx, (prod, price) in enumerate(zip(products, prices), start=1):
    print(f"#{idx}: {prod:<12} | Price: ₹{price:>6,}")

print()
print("--- sorted() vs reversed() ---")
sorted_prices = sorted(prices, reverse=True)
print(f"Prices descending: {sorted_prices}")

print()
print("--- any() and all() ---")
print(f"Are all products in stock? {all(in_stock)}")
print(f"Is at least one product in stock? {any(in_stock)}")"""))

cells.append(md_cell("""### **1.4 Conversion & Inspection Built-in Functions**
* **Type Conversion**: `int()`, `float()`, `str()`, `bool()`, `list()`, `tuple()`, `set()`, `dict()`, `bin()`, `hex()`.
* **`dir(object)`**: Lists all valid attributes and methods of an object.
* **`callable(object)`**: Checks if an object can be called like a function."""))

cells.append(code_cell("""# 1.4 Type Conversion & Introspection
num_str = "108"
num_int = int(num_str)
num_float = float(num_str)
num_bin = bin(num_int)
num_hex = hex(num_int)

print(f"String: {num_str} -> Int: {num_int} -> Float: {num_float} -> Binary: {num_bin} -> Hex: {num_hex}")

print(f"Is print callable? {callable(print)}")
print(f"Is num_int callable? {callable(num_int)}")

str_methods = [m for m in dir(str) if not m.startswith("__")][:8]
print(f"First 8 string methods available via dir(): {str_methods}")"""))

# ==============================================================================
# SECTION 3: LIBRARY & MODULE FUNCTIONS
# ==============================================================================
cells.append(md_cell("""---
## **Part 2: Library & Module Functions (Standard Library)**

### **What is a Library / Module Function?**
Python includes a **"Batteries Included" Standard Library** containing hundreds of modules. 
Unlike built-in functions, module functions live inside specific specialized files/packages and must be **imported** before you can use them.

```
┌─────────────────────────────────────────────────────────────┐
│                 Python Standard Library                     │
├──────────────┬──────────────┬──────────────┬────────────────┤
│    math      │    random    │   datetime   │   statistics   │
│ sqrt, ceil,  │ randint,     │ now, date,   │ mean, median,  │
│ floor, pi    │ choice, etc. │ timedelta    │ stdev, mode    │
└──────────────┴──────────────┴──────────────┴────────────────┘
```

### **The Three Ways to Import Modules:**
1. **`import module_name`**: Access via `module_name.function()` (Safest, preserves namespace clarity).
2. **`from module_name import function_name`**: Call `function_name()` directly.
3. **`import module_name as alias`**: Shorten long module names (e.g. `import datetime as dt`).

> [!WARNING]
> **Avoid `from module import *`**: Importing everything pollutes your local namespace and may overwrite existing variables or functions silently!"""))

cells.append(md_cell("""### **2.1 The `math` Module (Scientific & Mathematical Computations)**
Provides access to mathematical functions defined by the C standard."""))

cells.append(code_cell("""# 2.1 Exploring the math module
import math

radius = 7.5
circle_area = math.pi * (radius ** 2)
hypotenuse = math.hypot(3, 4)

print(f"Value of Pi (π)           : {math.pi}")
print(f"Value of Euler's number (e): {math.e}")
print(f"Circle Area (r=7.5)       : {circle_area:.4f}")
print(f"Hypotenuse of (3, 4)      : {hypotenuse}")
print(f"math.sqrt(144)            : {math.sqrt(144)}")
print(f"math.ceil(4.12)           : {math.ceil(4.12)}  (Rounds UP to nearest integer)")
print(f"math.floor(4.99)          : {math.floor(4.99)}  (Rounds DOWN to nearest integer)")
print(f"math.factorial(6)         : {math.factorial(6)} (6 * 5 * 4 * 3 * 2 * 1)")
print(f"math.gcd(48, 64)          : {math.gcd(48, 64)} (Greatest Common Divisor)")"""))

cells.append(md_cell("""### **2.2 The `random` Module (Random Numbers, Selections & Shuffling)**
Essential for simulations, game development, cryptography, data science sampling, and testing."""))

cells.append(code_cell("""# 2.2 Exploring the random module
import random

random.seed(42)

lucky_number = random.randint(1, 100)
random_float = random.uniform(10.5, 25.5)

participants = ["Ananya", "Rohan", "Priya", "Vikram", "Sneha", "Karan"]
winner = random.choice(participants)
podium = random.sample(participants, 3)

cards = ["Ace", "King", "Queen", "Jack", "10", "9"]
shuffled_cards = cards.copy()
random.shuffle(shuffled_cards)

print(f"Random integer [1, 100]  : {lucky_number}")
print(f"Random float [10.5, 25.5]: {random_float:.3f}")
print(f"Lucky Winner chosen      : {winner}")
print(f"Top 3 Winners (Sample)   : {podium}")
print(f"Original deck            : {cards}")
print(f"Shuffled deck            : {shuffled_cards}")"""))

cells.append(md_cell("""### **2.3 The `datetime` and `statistics` Modules**
* **`datetime`**: Work with dates, times, timestamps, and intervals.
* **`statistics`**: Calculate mean, median, mode, variance, and standard deviation."""))

cells.append(code_cell("""# 2.3 datetime and statistics modules
from datetime import datetime, date, timedelta
import statistics

now = datetime.now()
formatted_time = now.strftime("%A, %d %B %Y | %I:%M:%S %p")
future_date = date.today() + timedelta(days=45)

print("--- datetime module ---")
print(f"Current Timestamp: {formatted_time}")
print(f"Date after 45 days from today: {future_date}")

exam_marks = [72, 85, 90, 85, 94, 78, 88, 85, 92, 60]

print()
print("--- statistics module ---")
print(f"Scores dataset     : {exam_marks}")
print(f"Mean (Average)     : {statistics.mean(exam_marks):.2f}")
print(f"Median (Middle)    : {statistics.median(exam_marks)}")
print(f"Mode (Most Common) : {statistics.mode(exam_marks)}")
print(f"Standard Deviation : {statistics.stdev(exam_marks):.2f}")"""))

# ==============================================================================
# SECTION 4: USER-DEFINED FUNCTIONS (UDF)
# ==============================================================================
cells.append(md_cell("""---
## **Part 3: User-Defined Functions (UDF) - The Core Building Block**

### **What is a User-Defined Function?**
When Python's built-in functions don't solve your exact problem, you create your own custom function using the **`def`** keyword!

```
                  Anatomy of a Python Function
                  
  Keyword    Function Name       Parameters (Inputs)
    │             │                      │
   def     calculate_tax(income, tax_rate=0.18):
       \"\"\"Calculate payable tax for a given income.\"\"\"  ◄── Docstring
       # Function Body (Indented Statements)
       if income <= 0:
           return 0.0
       tax_amount = income * tax_rate
       return tax_amount  ◄── Return Value (Output)
         │          │
      Keyword    Expression Handed Back to Caller
```

### **The Three Phases of Functions:**
1. **Definition**: Written once using `def name(parameters):`.
2. **Call / Invocation**: Executed as many times as needed using `name(arguments)`.
3. **Return**: The function finishes execution and hands a result back to the caller."""))

cells.append(md_cell("""### **3.1 Basic Function Syntax & Docstrings**
A function can:
- Take no inputs and return nothing (`None`).
- Take inputs and produce an output (`return`).
- Include a **docstring** (`\"\"\"...\"\"\"`) to document what it does."""))

cells.append(code_cell("""# 3.1 Defining and Calling Your First Functions

def display_welcome_banner():
    \"\"\"Displays an eye-catching welcome message.\"\"\"
    print("=" * 50)
    print("🚀 WELCOME TO PYTHON FUNCTION WORKSHOP 🚀")
    print("=" * 50)

def calculate_rectangle_area(width, height):
    \"\"\"
    Computes the area of a rectangle.
    
    Parameters:
        width (float): The horizontal dimension.
        height (float): The vertical dimension.
        
    Returns:
        float: The calculated area (width * height).
    \"\"\"
    area = width * height
    return area

display_welcome_banner()

w, h = 12.5, 8.0
room_area = calculate_rectangle_area(w, h)
print(f"Room Dimensions: {w}m x {h}m -> Total Area: {room_area} sq. meters")

print()
print("--- Function Docstring Inspection ---")
print(calculate_rectangle_area.__doc__.strip())"""))

cells.append(md_cell("""### **3.2 `return` vs `print()`: The Most Common Beginner Confusion!**
* **`print()`** simply displays text on your screen (stdout). It does **NOT** give the value to your code for future calculations. A function with only `print()` actually returns **`None`**!
* **`return`** exits the function immediately and passes the resulting data back to the caller so you can store it in a variable, pass it to another function, or perform math on it."""))

cells.append(code_cell("""# 3.2 Demonstrating the difference between print() and return

def bad_adder(a, b):
    print(f"[Inside bad_adder] Sum is: {a + b}")

def good_adder(a, b):
    return a + b

result1 = bad_adder(10, 20)
print(f"Value stored in result1: {result1} (Type: {type(result1)})")

result2 = good_adder(10, 20)
print(f"Value stored in result2: {result2} (Type: {type(result2)})")

total = result2 * 5
print(f"result2 multiplied by 5 = {total}")"""))

cells.append(md_cell("""### **3.3 Parameters vs Arguments & Argument Types**
* **Parameter**: The variable name listed inside the parentheses in the function **definition** (placeholder).
* **Argument**: The actual real value or expression passed into the function when it is **called**.

Python supports 4 primary ways to pass arguments:
1. **Positional Arguments**: Assigned based on their position/order.
2. **Keyword Arguments**: Assigned by parameter name explicitly (`param=value`).
3. **Default Arguments**: Fallback values used when caller omits that argument.
4. **Arbitrary Arguments (`*args` and `**kwargs`)**: Accept dynamic number of arguments."""))

cells.append(code_cell("""# 3.3 Positional, Keyword, and Default Arguments

def generate_bill(customer_name, product, price, quantity=1, discount_percent=0.0):
    \"\"\"Calculates order invoice with optional default quantity and discount.\"\"\"
    gross = price * quantity
    discount_amount = gross * (discount_percent / 100)
    net_total = gross - discount_amount
    
    print(f"Invoice for: {customer_name}")
    print(f"  Item: {product} x {quantity} @ ₹{price:,.2f}")
    if discount_percent > 0:
        print(f"  Discount ({discount_percent}%): -₹{discount_amount:,.2f}")
    print(f"  Total Payable: ₹{net_total:,.2f}")
    print()
    return net_total

bill1 = generate_bill("Aditi", "Wireless Mouse", 1200)
bill2 = generate_bill("Rahul", "Mechanical Keyboard", 3500, 2, 10.0)
bill3 = generate_bill(
    quantity=3,
    price=850,
    product="USB-C Hub",
    customer_name="Sameer",
    discount_percent=5.0
)"""))

cells.append(md_cell("""### **3.4 The Infamous "Mutable Default Argument" Trap!**
> [!CAUTION]
> **Warning**: Default arguments in Python are evaluated **once** when the function is defined, **not** each time it is called.
> If you use a mutable object (like a `list` or `dict`) as a default parameter, all calls share the **exact same object**!

Let's see the bug and the correct Pythonic solution."""))

cells.append(code_cell("""# 3.4 The Mutable Default Argument Gotcha

# BAD PRACTICE: Shared mutable default list
def buggy_append(item, item_list=[]):
    item_list.append(item)
    return item_list

print("--- The Buggy Behavior (Shared List) ---")
print("Call 1:", buggy_append("Apple"))
print("Call 2:", buggy_append("Banana"))
print("Call 3:", buggy_append("Cherry"))

# CORRECT PYTHONIC IDIOM: Use None as default
def safe_append(item, item_list=None):
    if item_list is None:
        item_list = []
    item_list.append(item)
    return item_list

print()
print("--- The Safe & Correct Behavior ---")
print("Call 1:", safe_append("Apple"))
print("Call 2:", safe_append("Banana"))
print("Call 3:", safe_append("Cherry"))"""))

cells.append(md_cell("""### **3.5 Variable-Length Arguments: `*args` and `**kwargs`**
* **`*args` (Arbitrary Positional Arguments)**: Collects extra positional arguments into a **tuple**.
* **`**kwargs` (Arbitrary Keyword Arguments)**: Collects extra named arguments into a **dictionary**."""))

cells.append(code_cell("""# 3.5 Mastering *args and **kwargs

def calculate_statistics(*numbers):
    \"\"\"Calculates count, sum, min, max, and average for any quantity of numbers.\"\"\"
    if not numbers:
        return {"count": 0, "sum": 0, "avg": 0}
    
    total = sum(numbers)
    return {
        "count": len(numbers),
        "sum": total,
        "min": min(numbers),
        "max": max(numbers),
        "avg": round(total / len(numbers), 2)
    }

print("Stats with 3 numbers:", calculate_statistics(10, 20, 30))
print("Stats with 6 numbers:", calculate_statistics(5, 15, 25, 35, 45, 55))

def build_user_profile(user_id, username, **additional_info):
    \"\"\"Builds a flexible user profile dictionary.\"\"\"
    profile = {
        "user_id": user_id,
        "username": username,
        "status": "active"
    }
    for key, val in additional_info.items():
        profile[key] = val
    return profile

user1 = build_user_profile(101, "coder_sagar", role="Admin", city="Mumbai", experience_yrs=5)
user2 = build_user_profile(102, "neha_dev", role="Data Analyst", language="Python")

print()
print("User 1 Profile:", user1)
print("User 2 Profile:", user2)"""))

cells.append(md_cell("""### **3.6 Combining Everything & Returning Multiple Values**
In Python, a function can return multiple values separated by commas. Python automatically packs them into a **tuple**, which the caller can unpack easily!"""))

cells.append(code_cell("""# 3.6 Returning multiple values & combining argument types

def analyze_text(text):
    \"\"\"Analyzes text and returns character count, word count, and vowels count.\"\"\"
    char_count = len(text)
    words = text.split()
    word_count = len(words)
    vowels = sum(1 for ch in text.lower() if ch in "aeiou")
    return char_count, word_count, vowels

sample_quote = "Python functions are powerful, reusable, and elegant!"
chars, words, vowels = analyze_text(sample_quote)

print(f"Sample Text: '{sample_quote}'")
print(f"Characters : {chars}")
print(f"Words      : {words}")
print(f"Vowels     : {vowels}")"""))

# ==============================================================================
# SECTION 5: VARIABLE SCOPE & LEGB RULE
# ==============================================================================
cells.append(md_cell("""---
## **Part 4: Variable Scope & The LEGB Rule**

### **What is Variable Scope?**
**Scope** refers to the region of a program where a variable is visible and accessible. 
Not all variables are accessible from everywhere!

### **The LEGB Rule (Lookup Order):**
When Python encounters a variable name, it searches for it in this strict hierarchical order:

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Local (L)      : Inside the currently executing function. │
├─────────────────────────────────────────────────────────────┤
│ 2. Enclosing (E)  : Inside any enclosing outer functions.   │
├─────────────────────────────────────────────────────────────┤
│ 3. Global (G)     : Top level of the script/module.         │
├─────────────────────────────────────────────────────────────┤
│ 4. Built-in (B)   : Preloaded Python names (len, str, etc.) │
└─────────────────────────────────────────────────────────────┘
```

If the variable is not found in any of the four, Python raises a `NameError`."""))

cells.append(code_cell("""# 4.1 Demonstrating Local vs Global Scope
global_counter = 100

def check_scope():
    local_counter = 25
    print(f"[Inside check_scope] Local counter : {local_counter}")
    print(f"[Inside check_scope] Global counter: {global_counter}")

check_scope()
print(f"[Outside] Global counter: {global_counter}")"""))

cells.append(md_cell("""### **4.2 The `global` and `nonlocal` Keywords**
* **`global var_name`**: Tells Python that you want to **modify** the global variable inside the function instead of creating a new local variable.
* **`nonlocal var_name`**: Used in nested functions to modify a variable in the enclosing (outer) function's scope."""))

cells.append(code_cell("""# 4.2 The global and nonlocal keywords

bank_vault_balance = 50000

def withdraw_cash(amount):
    global bank_vault_balance
    if amount <= bank_vault_balance:
        bank_vault_balance -= amount
        print(f"Withdrawn: ₹{amount:,} | Remaining Vault: ₹{bank_vault_balance:,}")
    else:
        print("Transaction Denied: Insufficient vault funds!")

withdraw_cash(12000)
withdraw_cash(8000)

def make_counter(start_value=0):
    count = start_value
    
    def increment():
        nonlocal count
        count += 1
        return count
        
    return increment

my_click_counter = make_counter(10)
print()
print("--- nonlocal Counter Demo ---")
print(f"Click 1: {my_click_counter()}")
print(f"Click 2: {my_click_counter()}")
print(f"Click 3: {my_click_counter()}")"""))

# ==============================================================================
# SECTION 6: RECURSIVE FUNCTIONS
# ==============================================================================
cells.append(md_cell("""---
## **Part 5: Recursive Functions (Functions Calling Themselves)**

### **What is Recursion?**
A **recursive function** is a function that solves a problem by calling a smaller copy of itself.
Think of Russian nesting dolls (Matryoshka): you open a large doll to find a slightly smaller doll inside, until you finally reach the smallest doll that cannot be opened!

```
                  ┌───────────────────────────────┐
                  │    ANATOMY OF RECURSION       │
                  └──────────────┬────────────────┘
                                 │
         ┌───────────────────────┴───────────────────────┐
         ▼                                               ▼
  1. BASE CASE                                    2. RECURSIVE CASE
  • The stopping condition                        • The function calling itself
  • Directly returns without recursion            • MUST move closer to base case
  • Prevents infinite loop stack overflow         • e.g., n * factorial(n - 1)
```

### **The Call Stack Visualized:**
When a function calls itself, Python pushes the current state onto the **Call Stack** (LIFO: Last In, First Out). 
Once the **Base Case** is met, the stack unwinds (pops) returning values back up the chain!"""))

cells.append(md_cell("""### **5.1 The Simplest Recursive Function: Countdown**
Before doing complex math, let's understand recursion with a simple countdown."""))

cells.append(code_cell("""# 5.1 Simple Countdown using Recursion

def recursive_countdown(n):
    if n <= 0:
        print("🚀 Blast Off! (Base Case Reached)")
        return
        
    print(f"T-minus {n}...")
    recursive_countdown(n - 1)

recursive_countdown(5)"""))

cells.append(md_cell("""### **5.2 Factorial ($n!$) with Visual Trace**
The mathematical definition of factorial is naturally recursive:
$$n! = n \\times (n - 1)!$$
With the base case:
$$0! = 1 \\quad \\text{and} \\quad 1! = 1$$

Let's write a factorial function with detailed execution tracing so you can watch frames being pushed and popped!"""))

cells.append(code_cell("""# 5.2 Factorial with Call Stack Trace

def factorial_traced(n, depth=0):
    indent = "    " * depth
    print(f"{indent}--> Entering factorial({n})")
    
    if n <= 1:
        print(f"{indent}<-- Base Case reached: factorial({n}) = 1")
        return 1
        
    sub_result = factorial_traced(n - 1, depth + 1)
    result = n * sub_result
    
    print(f"{indent}<-- Unwinding: {n} * factorial({n-1}) = {result}")
    return result

print("Tracing factorial(4):")
final_ans = factorial_traced(4)
print()
print(f"Final Result of 4! = {final_ans}")"""))

cells.append(md_cell("""### **5.3 Classic Recursion Problems**
Let's explore three foundational recursive algorithms:
1. **Fibonacci Sequence**: $F(n) = F(n-1) + F(n-2)$
2. **Sum of Digits**: e.g., $4321 \\to 4 + 3 + 2 + 1 = 10$
3. **Palindrome String Checker**: e.g., `"radar"` is a palindrome."""))

cells.append(code_cell("""# 5.3 Three Classic Recursive Functions

def fibonacci(n):
    \"\"\"Returns the n-th Fibonacci number: 0, 1, 1, 2, 3, 5, 8, 13...\"\"\"
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

def sum_of_digits(num):
    \"\"\"Recursively computes the sum of individual digits.\"\"\"
    num = abs(num)
    if num < 10:
        return num
    return (num % 10) + sum_of_digits(num // 10)

def is_palindrome_recursive(text):
    \"\"\"Recursively tests if a string reads the same forwards and backwards.\"\"\"
    clean = "".join(ch.lower() for ch in text if ch.isalnum())
    
    def check(s):
        if len(s) <= 1:
            return True
        if s[0] != s[-1]:
            return False
        return check(s[1:-1])
        
    return check(clean)

print("--- 1. Fibonacci Series (first 10 terms) ---")
fib_series = [fibonacci(i) for i in range(10)]
print("Fibonacci terms [0..9]:", fib_series)

print()
print("--- 2. Sum of Digits ---")
test_num = 9482
print(f"Sum of digits in {test_num} = {sum_of_digits(test_num)} (9+4+8+2)")

print()
print("--- 3. Recursive Palindrome Checking ---")
words = ["Racecar", "Step on no pets", "Python", "madam"]
for w in words:
    print(f"'{w}': {is_palindrome_recursive(w)}")"""))

cells.append(md_cell("""### **5.4 Recursion Limits & Recursion vs Iteration**
What happens if you forget a base case or call a function too deeply?
Python has a built-in safety ceiling called the **Recursion Limit** (default is usually 1,000 frames) to protect your computer from crashing with a C stack overflow.

| Feature | Recursion | Iteration (Loops) |
| :--- | :--- | :--- |
| **Mechanism** | Function repeatedly calls itself | Loop structure (`for`/`while`) repeats block |
| **Termination** | Base case is satisfied | Loop condition becomes `False` |
| **Memory** | Uses call stack frames ($O(n)$ space) | Constant memory ($O(1)$ space) |
| **Speed** | Function call overhead | Generally faster and lighter |
| **Best Used For** | Trees, graphs, divide-and-conquer, nested structures | Linear sequences, counting, simple traversals |"""))

cells.append(code_cell("""# 5.4 Inspecting Python's Recursion Limit
import sys

current_limit = sys.getrecursionlimit()
print(f"Python's default recursion depth limit: {current_limit} calls")

def runaway_recursion(count=1):
    try:
        return runaway_recursion(count + 1)
    except RecursionError:
        print(f"Caught RecursionError safely after ~{count} recursive frames!")
        return count

runaway_recursion()"""))

# ==============================================================================
# SECTION 7: LAMBDA (ANONYMOUS) FUNCTIONS
# ==============================================================================
cells.append(md_cell("""---
## **Part 6: Lambda Functions (Anonymous Quick Functions)**

### **What is a Lambda Function?**
In Python, a **Lambda function** is a small, anonymous (unnamed) function defined inline using the `lambda` keyword. 

Unlike regular functions defined with `def`:
1. They have **no name** (unless assigned to a variable).
2. They are written in a **single line**.
3. They can take **any number of arguments**, but can contain **only one expression**.
4. The expression is evaluated and **automatically returned** (no `return` statement allowed!).

```
                    Syntax of a Lambda Function
                    
                 Keyword   Arguments   Expression (Auto Returned)
                    │          │             │
                 lambda      x, y     :    x + y
```

### **When Should You Use Lambda?**
* **Ideal for**: Short, throwaway functions passed into higher-order functions like `map()`, `filter()`, `sorted()`.
* **Avoid when**: The logic is complex, multi-line, or requires documentation."""))

cells.append(md_cell("""### **6.1 Comparing `def` vs `lambda`**
Let's see how regular functions translate into concise lambda expressions."""))

cells.append(code_cell("""# 6.1 Regular Function vs Lambda Function

def square_def(x):
    return x ** 2

square_lambda = lambda x: x ** 2

print(f"square_def(7)   : {square_def(7)}")
print(f"square_lambda(7): {square_lambda(7)}")

calculate_hypot = lambda a, b: (a**2 + b**2) ** 0.5
print(f"calculate_hypot(3, 4): {calculate_hypot(3, 4)}")

parity_check = lambda n: "Even" if n % 2 == 0 else "Odd"
print(f"Parity of 14: {parity_check(14)} | Parity of 21: {parity_check(21)}")"""))

cells.append(md_cell("""### **6.2 The Functional Trinity: `map()`, `filter()`, and `reduce()`**
The true power of Lambda shines when combined with Python's functional utilities:

1. **`map(function, iterable)`**: Applies `function` to every element in the iterable and yields transformed values.
2. **`filter(function, iterable)`**: Tests every element with `function` (which returns `True`/`False`) and yields only truthy elements.
3. **`reduce(function, iterable)`**: Cumulatively reduces an entire sequence to a **single final value** (from `functools` module)."""))

cells.append(code_cell("""# 6.2 Using lambda with map(), filter(), and reduce()
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Original Numbers: {numbers}")

squared_numbers = list(map(lambda x: x ** 2, numbers))
print(f"1. map() (Square of all): {squared_numbers}")

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"2. filter() (Even only) : {even_numbers}")

product_total = reduce(lambda acc, x: acc * x, numbers)
print(f"3. reduce() (Product)   : {product_total}")

cubed_odds = list(map(lambda x: x**3, filter(lambda x: x % 2 != 0, numbers)))
print(f"4. Pipeline (Cubed Odds): {cubed_odds}")"""))

cells.append(md_cell("""### **6.3 Custom Sorting with `sorted()` and `key=lambda`**
One of the most frequent uses of lambda in Python is providing a **custom sorting key** for complex structures (lists of tuples, dictionaries, or objects)."""))

cells.append(code_cell("""# 6.3 Custom Sorting with key=lambda

employees = [
    {"name": "Tanvi", "dept": "Engineering", "salary": 92000, "age": 29},
    {"name": "Dev",   "dept": "Marketing",   "salary": 64000, "age": 34},
    {"name": "Riya",  "dept": "Engineering", "salary": 115000, "age": 26},
    {"name": "Arjun", "dept": "Sales",       "salary": 58000, "age": 41},
    {"name": "Kavya", "dept": "Marketing",   "salary": 78000, "age": 31}
]

print("--- 1. Sorted by Salary (Descending) ---")
by_salary = sorted(employees, key=lambda emp: emp["salary"], reverse=True)
for emp in by_salary:
    print(f"  {emp['name']:<8} | ₹{emp['salary']:>7,} | {emp['dept']}")

print()
print("--- 2. Sorted by Age (Ascending) ---")
by_age = sorted(employees, key=lambda emp: emp["age"])
for emp in by_age:
    print(f"  {emp['name']:<8} | Age: {emp['age']} | {emp['dept']}")

print()
print("--- 3. Sorting 2D Points by distance from origin (x^2 + y^2) ---")
points = [(4, 5), (1, 2), (0, 3), (2, 2), (6, 1)]
sorted_points = sorted(points, key=lambda pt: pt[0]**2 + pt[1]**2)
print("Points sorted by distance from origin:", sorted_points)"""))

# ==============================================================================
# SECTION 8: ADVANCED FUNCTION CONCEPTS (BONUS)
# ==============================================================================
cells.append(md_cell("""---
## **Part 7: Advanced Superpowers (Taking Your Skills to the Next Level)**

As requested, here are valuable advanced concepts that will turn you into an expert Python developer!

### **7.1 First-Class Functions & Higher-Order Functions**
In Python, functions are **First-Class Citizens**! This means:
1. Functions can be assigned to variables.
2. Functions can be stored inside lists, tuples, or dictionaries.
3. Functions can be passed as arguments to other functions.
4. Functions can be returned from other functions."""))

cells.append(code_cell("""# 7.1 Functions as First-Class Citizens

def shout(text):
    return text.upper() + "!!!"

def whisper(text):
    return text.lower() + "... (shh)"

speaker = shout
print(speaker("Functions are first class citizens"))

text_transformer = {
    "loud": shout,
    "quiet": whisper
}
print(text_transformer["quiet"]("This is top secret"))

def apply_operation(func, data_list):
    return [func(item) for item in data_list]

words = ["python", "jupyter", "recursion", "lambda"]
print("Transformed:", apply_operation(shout, words))"""))

cells.append(md_cell("""### **7.2 Closures: Functions that Remember Their Environment**
A **closure** is an inner function that remembers and retains access to variables from its enclosing outer scope, even after the outer function has finished executing!"""))

cells.append(code_cell("""# 7.2 Creating Function Factories with Closures

def make_multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
percent_18 = make_multiplier(0.18)

print(f"double(15)       = {double(15)}")
print(f"triple(15)       = {triple(15)}")
print(f"18% GST on ₹5,000 = ₹{percent_18(5000):,.2f}")"""))

cells.append(md_cell("""### **7.3 Python Decorators (`@`): Wrapping & Enhancing Functions**
A **decorator** is an elegant Python feature that allows you to modify or extend the behavior of a function **without altering its source code**.
Decorators are commonly used for:
- Logging function calls.
- Benchmarking execution time.
- Authentication & access control.
- Caching results."""))

cells.append(code_cell("""# 7.3 Building a Custom Execution Timer Decorator
import time

def timing_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        elapsed = end_time - start_time
        print(f"⏱️ [{func.__name__}] took {elapsed:.6f} seconds to complete.")
        return result
    return wrapper

@timing_decorator
def compute_sum_of_squares(n):
    return sum(i ** 2 for i in range(1, n + 1))

@timing_decorator
def simulate_database_query():
    time.sleep(0.05)
    return {"status": "SUCCESS", "records_found": 150}

print("Running decorated functions:")
res1 = compute_sum_of_squares(500_000)
print(f"Sum calculated: {res1:,}")
print()
res2 = simulate_database_query()
print(f"Query Result: {res2}")"""))

cells.append(md_cell("""### **7.4 Generator Functions (`yield` vs `return`)**
When a regular function encounters `return`, it calculates everything, returns the result, and terminates.
A **generator function** uses the **`yield`** keyword. Instead of terminating, it pauses execution and yields values **one at a time on demand**, consuming almost zero memory!"""))

cells.append(code_cell("""# 7.4 Generators with yield vs return
import sys

def create_number_list(n):
    return [i for i in range(n)]

def create_number_generator(n):
    for i in range(n):
        yield i

N = 100_000
list_version = create_number_list(N)
gen_version = create_number_generator(N)

print(f"Memory used by full list of {N:,} items: {sys.getsizeof(list_version):,} bytes")
print(f"Memory used by generator for {N:,} items: {sys.getsizeof(gen_version):,} bytes")

print()
print("First 5 items generated on the fly:")
for _ in range(5):
    print(next(gen_version), end=" ")
print()"""))

# ==============================================================================
# SECTION 9: COMMON PITFALLS & BEST PRACTICES
# ==============================================================================
cells.append(md_cell("""---
## **Part 8: Common Mistakes & Best Practices**

### **Common Mistakes to Avoid:**
1. **Forgetting to `return`**: If you forget `return`, Python automatically returns `None`.
2. **Shadowing Built-in Names**: Never name a variable or function `list`, `str`, `sum`, `max`, or `dict`. Doing so hides the built-in function!
3. **Overusing `global`**: Excessive use of `global` makes code unpredictable and very hard to debug. Prefer passing parameters and returning results.
4. **Infinite Recursion**: Always ensure your recursive step moves strictly towards the base case.
5. **Over-complicating Lambdas**: If a lambda exceeds one simple line, rewrite it as a standard `def` function with a clear name.

---

### **Clean Code Checklist for Functions:**
* **Single Responsibility**: Each function should do **one thing and do it well**.
* **Descriptive Names**: Use snake_case verbs (`calculate_interest`, `fetch_user_data`, `is_valid_email`).
* **Keep Functions Short**: Ideal functions fit on a single screen (10 to 30 lines).
* **Use Docstrings**: Always document the inputs, outputs, and purpose for team readability.
* **Modern Type Hints**: Use Python 3 type hints (`def greet(name: str) -> str:`) to clarify expectations."""))

cells.append(code_cell("""# 8.1 Example of Clean Code with Type Hints and Single Responsibility

from typing import List, Tuple

def filter_passing_grades(scores: List[float], passing_threshold: float = 50.0) -> Tuple[List[float], float]:
    \"\"\"
    Filters scores that meet or exceed the passing threshold and computes their average.
    
    Args:
        scores (List[float]): Raw student assessment scores.
        passing_threshold (float): Minimum score required to pass (default: 50.0).
        
    Returns:
        Tuple[List[float], float]: Passing scores and their calculated class average.
    \"\"\"
    passing = [s for s in scores if s >= passing_threshold]
    average = sum(passing) / len(passing) if passing else 0.0
    return passing, round(average, 2)

test_scores = [42.5, 68.0, 75.5, 33.0, 89.0, 92.5, 51.0]
passed, avg = filter_passing_grades(test_scores)
print(f"All Scores: {test_scores}")
print(f"Passed     : {passed}")
print(f"Passing Avg: {avg}")"""))

# ==============================================================================
# SECTION 10: REAL-WORLD HANDS-ON PROJECTS
# ==============================================================================
cells.append(md_cell("""---
## **Part 9: Real-World Hands-on Practice Projects**

Let's integrate everything we learned into practical, real-world case studies!"""))

cells.append(md_cell("""### **Project 1: ATM Banking Transaction Engine**
A complete system with balance validation, withdrawal fees, PIN checking, and transaction logs."""))

cells.append(code_cell("""# Project 1: ATM Banking Transaction Engine

def create_bank_account(account_holder, initial_balance=0.0):
    balance = initial_balance
    transaction_history = [f"Account opened with initial deposit: ₹{initial_balance:,.2f}"]
    
    def deposit(amount):
        nonlocal balance
        if amount <= 0:
            return "Error: Deposit amount must be positive."
        balance += amount
        transaction_history.append(f"Deposited: ₹{amount:,.2f} | Balance: ₹{balance:,.2f}")
        return f"Successfully deposited ₹{amount:,.2f}. Current Balance: ₹{balance:,.2f}"
        
    def withdraw(amount, fee=10.0):
        nonlocal balance
        total_deduction = amount + fee
        if amount <= 0:
            return "Error: Withdrawal amount must be positive."
        if total_deduction > balance:
            return f"Declined: Insufficient funds. Required: ₹{total_deduction:,.2f}, Available: ₹{balance:,.2f}"
            
        balance -= total_deduction
        transaction_history.append(f"Withdrawn: ₹{amount:,.2f} (Fee: ₹{fee:,.2f}) | Balance: ₹{balance:,.2f}")
        return f"Dispensed ₹{amount:,.2f}. Current Balance: ₹{balance:,.2f}"
        
    def get_statement():
        print()
        print(f"--- Account Statement: {account_holder} ---")
        for entry in transaction_history:
            print(f"• {entry}")
        print(f"Final Available Balance: ₹{balance:,.2f}")
        print("-" * 45)
        
    return deposit, withdraw, get_statement

dep, withdr, stmt = create_bank_account("Vikram Malhotra", 10000.0)
print(dep(5000))
print(withdr(3000))
print(withdr(15000))
print(dep(2000))
stmt()"""))

cells.append(md_cell("""### **Project 2: E-Commerce Dynamic Cart & Discount Engine**
Uses `*args`, `**kwargs`, and lambda-based discount rules to calculate final checkout prices."""))

cells.append(code_cell("""# Project 2: E-Commerce Dynamic Cart & Discount Engine

def checkout_cart(*items, coupon=None, tax_rate=0.18, **shipping_meta):
    subtotal = sum(price * qty for _, price, qty in items)
    
    coupons = {
        "SAVE10": lambda amt: amt * 0.10,
        "VIP20":  lambda amt: amt * 0.20 if amt >= 2000 else 0.0,
        "FLAT500": lambda amt: min(500.0, amt * 0.5)
    }
    
    discount_fn = coupons.get(coupon, lambda amt: 0.0)
    discount = discount_fn(subtotal)
    taxable_amount = subtotal - discount
    tax = taxable_amount * tax_rate
    shipping_charge = 150.0 if shipping_meta.get("is_express", False) else 50.0
    final_total = taxable_amount + tax + shipping_charge
    
    print("=" * 60)
    print("🛒 ORDER CHECKOUT SUMMARY")
    print("=" * 60)
    for name, price, qty in items:
        print(f"• {name:<25} x {qty:<2} @ ₹{price:>7,.2f} = ₹{price * qty:>8,.2f}")
    print("-" * 60)
    print(f"Subtotal           : ₹{subtotal:>10,.2f}")
    print(f"Discount ({coupon or 'None'}): -₹{discount:>9,.2f}")
    print(f"GST ({int(tax_rate*100)}%)          : ₹{tax:>10,.2f}")
    print(f"Shipping Fee       : ₹{shipping_charge:>10,.2f} (Express: {shipping_meta.get('is_express', False)})")
    print("=" * 60)
    print(f"FINAL PAYABLE      : ₹{final_total:>10,.2f}")
    print("=" * 60)
    return final_total

cart_total = checkout_cart(
    ("Noise-Cancelling Headphones", 4500, 1),
    ("Laptop Stand", 1200, 2),
    ("Type-C Cable", 350, 3),
    coupon="VIP20",
    is_express=True,
    delivery_city="Bengaluru"
)"""))

# ==============================================================================
# SECTION 11: SUMMARY & QUICK REFERENCE SHEET
# ==============================================================================
cells.append(md_cell("""---
## **Part 10: Summary & Quick Reference Cheat Sheet**

| Function Type | Defining Keyword / Syntax | Key Characteristics | Typical Practical Use Case |
| :--- | :--- | :--- | :--- |
| **Built-in** | `len()`, `print()`, `range()` | Preloaded in Python, no import required, instant access. | Universal utility, data inspection, type conversions. |
| **Library / Module** | `import math`, `random.choice()` | Lives in standard library modules, needs explicit `import`. | Advanced math, datetime handling, random sampling. |
| **User-Defined (UDF)** | `def my_fn(a, b=10): ... return` | Reusable custom logic, named, supports docstrings & type hints. | Business logic, calculations, data processing steps. |
| **Variable `*args`** | `def fn(*args): ...` | Collects arbitrary positional arguments into a **tuple**. | Functions accepting any number of values (e.g. `sum_all`). |
| **Variable `**kwargs`** | `def fn(**kwargs): ...` | Collects arbitrary named arguments into a **dict**. | Configuration settings, dynamic parameters, filters. |
| **Recursive** | `def fn(n): if base: return; return fn(n-1)` | Calls itself, must have **Base Case** to prevent stack overflow. | Tree/graph traversal, divide-and-conquer, Factorial/Fibonacci. |
| **Lambda** | `lambda x, y: x + y` | Anonymous, single-line expression, implicit auto-return. | Quick callbacks for `map()`, `filter()`, `sorted(key=...)`. |
| **Generator** | `def fn(): yield value` | Produces elements lazily one-by-one, saves massive memory. | Streaming large datasets, infinite sequences, big files. |
| **Decorator** | `@decorator_name` | Wraps and extends another function without altering code. | Execution timing, authentication, logging, error handling. |

---

### **Congratulations! 🎓**
You have journeyed from the basics of built-in functions all the way through library modules, user-defined functions, recursion, lambdas, and advanced decorators. 
Keep experimenting, write clean code, and apply these concepts in your daily Python practice!

*Created for Python Practice & Study — Imarticus Learning*"""))

# Construct the full Jupyter Notebook structure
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
            "version": "3.12"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 5
}

output_path_primary = r"c:\Users\sagar\OneDrive\Desktop\python_practise_imarticus\python_functions.ipynb"
output_path_existing = r"c:\Users\sagar\OneDrive\Desktop\python_practise_imarticus\python__function.ipynb"

with open(output_path_primary, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)

with open(output_path_existing, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)

print(f"Successfully generated {output_path_primary} and {output_path_existing} with {len(cells)} cells.")
