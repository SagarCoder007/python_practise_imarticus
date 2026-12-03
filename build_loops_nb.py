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
cells.append(md_cell("""# **Python Loops (Iteration & Repetitive Control Flow)**

In computer programming, **loops** (or *iteration structures*) allow a program to repeat a specific block of code multiple times without rewriting the statements manually. 

Loops are vital for traversing data structures, automating repetitive calculations, processing streaming inputs, and powering algorithms. Python provides two primary loop constructs:
1. **`for` loop**: **Definite iteration** — repeats a block for each item in an iterable or sequence.
2. **`while` loop**: **Indefinite iteration** — repeats a block as long as a given condition remains **`True`**.

---

### **Visual Infographic Guide:**
<div align="center">
  <img src="python_loops.jpg" alt="Python Loops Visual Reference Guide" width="950"/>
</div>

---

### **Key Iteration Concepts Covered in this Guide:**
1. **The `for` Loop**: Traversing lists, tuples, strings, dictionaries, sets, and custom iterables.
2. **The `range()` Function**: Generating integer sequences (`range(stop)`, `range(start, stop)`, `range(start, stop, step)`).
3. **The `while` Loop**: Condition-driven repetition, counter updates, and sentinel loops.
4. **Loop Control Statements**:
   - **`break`**: Terminates the loop prematurely.
   - **`continue`**: Skips the rest of the current iteration and jumps to the next cycle.
   - **`pass`**: Syntactic placeholder for empty loop bodies.
5. **The Loop `else` Clause**: Unique Python feature (`for-else` and `while-else`) executed only when the loop completes without a `break`.
6. **Nested Loops**: Loops within loops for 2D matrices, coordinate systems, and star patterns.
7. **Built-in Iteration Helpers**: `enumerate()`, `zip()`, `reversed()`, and `sorted()`.
8. **Pythonic Comprehensions**: Elegant list and dictionary comprehensions replacing verbose loops.
9. **Common Pitfalls & Best Practices**: Modifying lists during iteration, avoiding infinite loops, off-by-one errors.
10. **Real-World Case Studies**: Prime numbers, loan amortization schedules, log parsing, password strength analyzer, and inventory stock tracking."""))

# ==============================================================================
# SECTION 2: THE FOR LOOP (DEFINITE ITERATION)
# ==============================================================================
cells.append(md_cell("""## **1. The `for` Loop (Definite Iteration)**

A `for` loop in Python is an **iterator-based loop**. Instead of relying on manual index counters like in C or Java, Python's `for` loop directly pulls items one by one from any **iterable** object.

An iterable can be a sequence (e.g., `list`, `tuple`, `str`, `range`) or a collection (e.g., `dict`, `set`, or a generator).

---

### **Syntax:**
```python
for item in iterable:
    # Code executed for each element
```

| Component | Purpose |
| :--- | :--- |
| `for` | Keyword introducing definite iteration. |
| `item` | Target variable assigned the value of the current element in each cycle. |
| `in` | Membership keyword binding the target variable to the iterable. |
| `iterable` | Any Python object capable of returning its members one at a time. |
| `:` | Delimiter marking the start of the indented block. |"""))

cells.append(code_cell("""# 1.1 Iterating over Basic Sequences (Lists, Tuples, and Strings)

# Iterating over a List
tech_stack = ["Python", "Pandas", "NumPy", "SQL", "Scikit-Learn"]
print("--- Learning Path ---")
for tech in tech_stack:
    print(f"Mastering: {tech}")

# Iterating over a String (character by character)
word = "PYTHON"
print("\\n--- Character Breakdown ---")
for char in word:
    print(f"Letter: {char}", end=" | ")
print()

# Accumulating values in a list of numbers
sales = [12000, 15500, 18200, 9800, 24000]
total_sales = 0

for sale in sales:
    total_sales += sale

average_sale = total_sales / len(sales)
print(f"\\nTotal Sales  : ₹{total_sales:,.2f}")
print(f"Average Sale : ₹{average_sale:,.2f}")"""))

cells.append(code_cell("""# 1.2 Iterating over Dictionaries
product_inventory = {
    "Laptop": 15,
    "Wireless Mouse": 45,
    "Mechanical Keyboard": 28,
    "USB-C Hub": 60,
    "27-inch Monitor": 12
}

# Default iteration traverses keys
print("--- Product Keys ---")
for product in product_inventory:
    print(f"- {product}")

# Iterating over values using .values()
total_stock = 0
for count in product_inventory.values():
    total_stock += count
print(f"\\nTotal units in warehouse: {total_stock}")

# Iterating over key-value pairs using .items()
print("\\n--- Full Inventory Status ---")
print(f"{'Product Name':<22} | {'In Stock':<10} | {'Status'}")
print("-" * 48)
for item_name, quantity in product_inventory.items():
    status = "Low Stock ⚠️" if quantity < 20 else "Healthy Stock "
    print(f"{item_name:<22} | {quantity:<10} | {status}")"""))

cells.append(code_cell("""# 1.3 Iterating over Sets
unique_visitor_countries = {"India", "Germany", "United States", "Japan", "Brazil", "India"}

print(f"Unique Countries Count: {len(unique_visitor_countries)}")
for country in sorted(unique_visitor_countries):
    print(f"🌍 Visitor from: {country}")"""))

# ==============================================================================
# SECTION 3: THE RANGE() FUNCTION IN LOOPS
# ==============================================================================
cells.append(md_cell("""## **2. The `range()` Function in Loops**

The built-in `range()` function generates an immutable sequence of integers on demand. It is the standard tool in Python when you need to run a loop a fixed number of times or iterate through numeric ranges.

---

### **Forms of `range()`:**
| Syntax | Parameters | Generated Values | Example | Output |
| :--- | :--- | :--- | :--- | :--- |
| `range(stop)` | Stop only | Starts at `0`, increments by `1`, stops at `stop - 1` | `range(5)` | `0, 1, 2, 3, 4` |
| `range(start, stop)` | Start & Stop | Starts at `start`, increments by `1`, stops at `stop - 1` | `range(2, 6)` | `2, 3, 4, 5` |
| `range(start, stop, step)` | Start, Stop, Step | Starts at `start`, changes by `step`, stops before `stop` | `range(1, 10, 2)` | `1, 3, 5, 7, 9` |
| `range(start, stop, -step)` | Negative step | Decrements from `start` down to `stop + 1` | `range(5, 0, -1)` | `5, 4, 3, 2, 1` |

> [!NOTE]
> In Python 3, `range()` is **lazy** (it produces numbers one at a time when iterated, using minimal memory $O(1)$ regardless of range length)."""))

cells.append(code_cell("""# 2.1 Exploring range() variations
import sys

# Form 1: range(stop)
print("1. range(5):", list(range(5)))

# Form 2: range(start, stop)
print("2. range(10, 16):", list(range(10, 16)))

# Form 3: range(start, stop, step) - Even numbers
print("3. range(0, 21, 5):", list(range(0, 21, 5)))

# Form 4: Countdown with negative step
print("4. range(10, 0, -2):", list(range(10, 0, -2)))

# Memory Efficiency demonstration:
range_small = range(10)
range_huge = range(10_000_000)

print(f"\\nMemory size of range(10): {sys.getsizeof(range_small)} bytes")
print(f"Memory size of range(10,000,000): {sys.getsizeof(range_huge)} bytes")
print("Notice that range() does not pre-allocate millions of numbers in memory!")"""))

cells.append(code_cell("""# 2.2 Calculating Mathematical Series with range()
# Sum of first N natural numbers: 1 + 2 + 3 + ... + N
n = 100
total_sum = 0

for i in range(1, n + 1):
    total_sum += i

# Verification using mathematical formula: n * (n + 1) // 2
formula_sum = n * (n + 1) // 2

print(f"Sum of numbers from 1 to {n} via loop   : {total_sum}")
print(f"Sum of numbers from 1 to {n} via formula: {formula_sum}")
print(f"Do both results match? {total_sum == formula_sum}")"""))

# ==============================================================================
# SECTION 4: THE WHILE LOOP (INDEFINITE ITERATION)
# ==============================================================================
cells.append(md_cell("""## **3. The `while` Loop (Indefinite Iteration)**

A `while` loop executes a block of statements repeatedly **as long as a target condition remains `True`**.

It is used when the number of iterations is **not known in advance**, but instead depends on dynamic events (e.g., waiting for user input, polling an API, convergence in a numerical algorithm, or state transitions).

---

### **Syntax:**
```python
while condition:
    # Loop body statements
    # State update / increment (must eventually make condition False)
```

### **Four Critical Parts of a While Loop:**
1. **Initialization**: Declaring and setting the initial value of the loop control variable.
2. **Condition**: Boolean expression evaluated before each iteration.
3. **Loop Body**: Code executed whenever the condition is `True`.
4. **Update / Mutation**: Changing the loop control variable so the condition will eventually evaluate to `False`.

> [!WARNING]
> If the loop control variable is never updated, or the condition can never become `False`, the loop becomes an **infinite loop**, locking up your program!"""))

cells.append(code_cell("""# 3.1 Basic while loop: Controlled Counter & Countdown
print("--- Counting Up ---")
count = 1
while count <= 5:
    print(f"Counter: {count}")
    count += 1  # Crucial: increments counter to avoid infinite loop

print("\\n--- Rocket Launch Countdown ---")
timer = 5
while timer > 0:
    print(f"T-minus {timer} seconds...")
    timer -= 1
print(" Liftoff! Rocket has cleared the launchpad.")"""))

cells.append(code_cell("""# 3.2 State-driven while loop: Simulating Battery Discharge
battery_level = 100
discharge_rate = 18
session_minutes = 0

print(f"{'Time Elapsed':<15} | {'Battery %':<12} | {'Power Status'}")
print("-" * 50)

while battery_level > 20:
    print(f"{session_minutes:<3} minutes     | {battery_level:<3}%       | Optimal Performance")
    battery_level -= discharge_rate
    session_minutes += 30

print(f"{session_minutes:<3} minutes     | {battery_level:<3}%       | ⚠️ Low Battery Mode Activated!")"""))

cells.append(code_cell("""# 3.3 Mathematical while loop: Digit Reversal & Sum of Digits
original_number = 98452
temp_num = original_number
reversed_num = 0
sum_of_digits = 0

while temp_num > 0:
    remainder = temp_num % 10          # Extract last digit
    reversed_num = (reversed_num * 10) + remainder
    sum_of_digits += remainder
    temp_num = temp_num // 10          # Strip off last digit

print(f"Original Number : {original_number}")
print(f"Reversed Number : {reversed_num}")
print(f"Sum of Digits   : {sum_of_digits}")"""))

# ==============================================================================
# SECTION 5: LOOP CONTROL STATEMENTS (BREAK, CONTINUE, PASS)
# ==============================================================================
cells.append(md_cell("""## **4. Loop Control Statements (`break`, `continue`, `pass`)**

Loop control statements alter the standard sequential execution flow inside loops:

| Statement | Behavior | Flowchart Action | Typical Use Case |
| :--- | :--- | :--- | :--- |
| **`break`** | Immediately terminates the entire loop and jumps to the code following the loop. | Exits loop completely | Early exit when target item is found or error threshold exceeded. |
| **`continue`** | Skips the remaining lines of the **current** iteration and starts the next iteration immediately. | Skips to loop header | Ignoring invalid inputs, skipping comments, filtering outliers. |
| **`pass`** | A null statement (no-op). Does nothing and acts as a syntactic placeholder. | Continues normally | Empty loop body during prototyping or mocking. |"""))

cells.append(code_cell("""# 4.1 The 'break' Statement: Early Search Termination
students = ["Aditya", "Sneha", "Karan", "Meera", "Vikram", "Tanvi"]
target_student = "Meera"

print("Searching for target student in registry...")
search_steps = 0

for student in students:
    search_steps += 1
    print(f"Checking record #{search_steps}: {student}")
    if student == target_student:
        print(f" Match Found! Found '{target_student}' in {search_steps} steps.")
        break  # Stops searching remaining students immediately!

print("Search operation concluded.")"""))

cells.append(code_cell("""# 4.2 The 'continue' Statement: Data Filtering
transaction_amounts = [1500, -250, 4200, 0, -80, 3100, 7500, -500]

print("Processing valid deposits (ignoring refunds and zero transactions):")
valid_deposits_total = 0
processed_count = 0

for tx in transaction_amounts:
    if tx <= 0:
        # Skip negative (refunds) or 0 values
        continue
    
    valid_deposits_total += tx
    processed_count += 1
    print(f"  Processed deposit #{processed_count}: +₹{tx:,}")

print("-" * 40)
print(f"Total valid deposits processed: ₹{valid_deposits_total:,}")"""))

cells.append(code_cell("""# 4.3 The 'pass' Statement in Loops
# 'pass' allows code blocks to exist without raising an IndentationError
data_records = ["header_v1", 1024, 2048, None, "footer_v1"]

for record in data_records:
    if isinstance(record, str) and record.startswith("header"):
        # Header processing logic will be implemented in v2
        pass
    elif record is None:
        pass  # Null records ignored intentionally
    else:
        print(f"Processing payload data: {record}")"""))

cells.append(code_cell("""# 4.4 Combining 'break' and 'continue': Sensor Data Stream Monitor
# Simulates reading 10 sensor measurements
sensor_readings = [24.5, 25.1, -999.0, 26.0, -999.0, 25.8, 88.5, 26.2]
# -999.0 represents sensor glitch (should be skipped with 'continue')
# Readings > 80.0 represent dangerous overheating (must 'break' immediately)

print("--- Real-time Telemetry Monitor ---")
for idx, temp in enumerate(sensor_readings, start=1):
    if temp == -999.0:
        print(f"Sample #{idx}: [Glitch Detected] Skipping corrupt sensor packet.")
        continue
    
    if temp >= 80.0:
        print(f"Sample #{idx}: 🚨 CRITICAL OVERHEAT ({temp}°C)! Halting reactor immediately!")
        break
        
    print(f"Sample #{idx}: Temperature normal ({temp}°C)")"""))

# ==============================================================================
# SECTION 6: THE LOOP ELSE CLAUSE
# ==============================================================================
cells.append(md_cell("""## **5. The Loop `else` Clause (`for-else` and `while-else`)**

Python features a rarely understood yet remarkably powerful syntax: attaching an **`else`** block directly to a `for` or `while` loop!

---

### **The Golden Rule of Loop `else`:**
> **The `else` block executes ONLY IF the loop finishes its iterations normally without encountering a `break` statement.**

If the loop is interrupted by a `break`, the `else` block is **skipped**.

```python
for item in iterable:
    if condition:
        break  # Skips the else block below!
else:
    # Runs ONLY if the loop completed all iterations naturally
```

This completely eliminates the need for clumsy boolean flag variables like `found = False`!"""))

cells.append(code_cell("""# 5.1 'for-else' in Search Operations
def search_product_catalog(catalog, query):
    print(f"Searching catalog for '{query}'...")
    for item in catalog:
        if item.lower() == query.lower():
            print(f" '{item}' is currently in stock!")
            break
    else:
        # Executes only if the loop ran to completion without finding the item
        print(f"❌ Sorry, '{query}' was not found in our catalog.")

inventory = ["iPhone 15", "MacBook Pro", "AirPods Max", "iPad Air", "Apple Watch"]

# Test Case 1: Item Present
search_product_catalog(inventory, "MacBook Pro")

# Test Case 2: Item Absent
print()
search_product_catalog(inventory, "PlayStation 5")"""))

cells.append(code_cell("""# 5.2 'while-else': User Login Authentication (Limited Retries)
def simulate_pin_entry(correct_pin, attempts_list):
    max_attempts = 3
    attempt_count = 0
    
    while attempt_count < max_attempts:
        entered_pin = attempts_list[attempt_count]
        attempt_count += 1
        print(f"Attempt {attempt_count}/{max_attempts}: User typed PIN '{entered_pin}'")
        
        if entered_pin == correct_pin:
            print(" PIN Accepted. Access granted!")
            break  # Successful login: breaks out and bypasses the else block!
        else:
            print("   Incorrect PIN. Please try again.")
    else:
        # Executes only if 3 attempts were exhausted without a successful break
        print("⛔ Security Alert: Maximum attempts exceeded. Account is locked for 24 hours.")

print("--- Scenario A: User Enters Correct PIN on 2nd Attempt ---")
simulate_pin_entry(correct_pin=4455, attempts_list=[1122, 4455, 9999])

print("\\n--- Scenario B: User Enters Wrong PIN 3 Times ---")
simulate_pin_entry(correct_pin=4455, attempts_list=[1111, 2222, 3333])"""))

# ==============================================================================
# SECTION 7: NESTED LOOPS (MULTI-DIMENSIONAL ITERATION)
# ==============================================================================
cells.append(md_cell("""## **6. Nested Loops (Multi-dimensional Iteration)**

A **nested loop** is a loop located inside another loop. 

For each single iteration of the **outer loop**, the **inner loop** executes through all of its iterations from start to finish.

---

### **Execution Model:**
- If the outer loop runs $M$ times, and the inner loop runs $N$ times, the innermost statement executes $M \\times N$ times.
- Common applications:
  - 2D Grids, Matrices, Image pixels $(row, col)$
  - Pairwise comparisons and permutations
  - Coordinate systems $(x, y, z)$
  - Generating formatted geometric patterns"""))

cells.append(code_cell("""# 6.1 Coordinate Grid & 2D Matrix Traversal
# Iterating over rows and columns of a matrix
matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

print("--- Matrix Traversal (Row, Col) ---")
for row_idx, row in enumerate(matrix):
    for col_idx, value in enumerate(row):
        print(f"Element [{row_idx}][{col_idx}] = {value:2d}", end="  |  ")
    print()  # Newline after each row"""))

cells.append(code_cell("""# 6.2 Multiplication Table (1 to 5)
print("--- Multiplication Table (1 to 5) ---")
print("    " + " ".join([f"{col:4d}" for col in range(1, 6)]))
print("    " + "-" * 24)

for row in range(1, 6):
    row_str = f"{row:2d} |"
    for col in range(1, 6):
        row_str += f"{row * col:5d}"
    print(row_str)"""))

cells.append(code_cell("""# 6.3 Classic Pattern Printing Using Nested Loops
# Pattern 1: Right-angled Triangle
print("Pattern 1: Right-Angled Triangle")
height = 5
for i in range(1, height + 1):
    for j in range(i):
        print("* ", end="")
    print()

# Pattern 2: Centered Pyramid
print("\\nPattern 2: Centered Pyramid")
for i in range(1, height + 1):
    # Print leading spaces
    for s in range(height - i):
        print(" ", end="")
    # Print stars
    for star in range(2 * i - 1):
        print("*", end="")
    print()

# Pattern 3: Number Floyd's Triangle
print("\\nPattern 3: Floyd's Number Triangle")
num = 1
for row in range(1, 5):
    for col in range(row):
        print(f"{num:2d}", end=" ")
        num += 1
    print()"""))

# ==============================================================================
# SECTION 8: ESSENTIAL ITERATION TOOLS
# ==============================================================================
cells.append(md_cell("""## **7. Built-in Iteration Helpers (`enumerate`, `zip`, `reversed`, `sorted`)**

Writing clean Pythonic loops avoids cumbersome manual index variables. Python includes powerful built-in iterator functions:

| Function | Signature | What It Does |
| :--- | :--- | :--- |
| **`enumerate()`** | `enumerate(iterable, start=0)` | Yields `(index, item)` pairs on each iteration. |
| **`zip()`** | `zip(iter1, iter2, ...)` | Combines multiple iterables pairwise in parallel. Stops at shortest sequence. |
| **`reversed()`** | `reversed(sequence)` | Iterates through elements in reverse order without mutating the original list. |
| **`sorted()`** | `sorted(iterable, reverse=False)` | Returns elements in sorted order during iteration. |"""))

cells.append(code_cell("""# 7.1 Using enumerate() for Clean Indexing
races_winners = ["Max Verstappen", "Lewis Hamilton", "Charles Leclerc", "Lando Norris"]

print("--- Formula 1 Podium Positions ---")
# 'start=1' makes the index 1-based instead of 0-based
for position, driver in enumerate(races_winners, start=1):
    medal = "🥇" if position == 1 else "🥈" if position == 2 else "🥉" if position == 3 else "  "
    print(f"Rank {position} {medal}: {driver}")"""))

cells.append(code_cell("""# 7.2 Using zip() for Parallel Iteration
students = ["Aarav", "Meera", "Rohan", "Pooja"]
math_marks = [92, 85, 78, 96]
science_marks = [88, 90, 74, 98]

print(f"{'Student':<10} | {'Math':<6} | {'Science':<8} | {'Total':<6} | {'Average'}")
print("-" * 50)

# zip() pairs items from all three lists side-by-side
for name, math, sci in zip(students, math_marks, science_marks):
    total = math + sci
    avg = total / 2
    print(f"{name:<10} | {math:<6} | {sci:<8} | {total:<6} | {avg:.1f}")

# Creating a Dictionary directly using zip()
subject_scores = dict(zip(students, math_marks))
print(f"\\nDictionary generated via zip: {subject_scores}")"""))

cells.append(code_cell("""# 7.3 Using reversed() and sorted() in Loops
scores = [45, 92, 18, 77, 85, 63]

print(f"Original list preserved: {scores}")

print("\\nIterating in Ascending Order:")
for s in sorted(scores):
    print(s, end=" ")
print()

print("\\nIterating in Descending Order:")
for s in sorted(scores, reverse=True):
    print(s, end=" ")
print()

print("\\nIterating in Reverse of Original Sequence:")
for s in reversed(scores):
    print(s, end=" ")
print()"""))

# ==============================================================================
# SECTION 9: LIST AND DICTIONARY COMPREHENSIONS
# ==============================================================================
cells.append(md_cell("""## **8. List & Dictionary Comprehensions (Pythonic Loops)**

A **comprehension** is an elegant, concise shorthand for creating a new list, dictionary, or set by transforming elements from an iterable.

---

### **List Comprehension Syntax:**
```python
[expression for item in iterable if condition]
```

### **Equivalence:**
```python
# Traditional Loop:
new_list = []
for item in iterable:
    if condition:
        new_list.append(expression)

# Pythonic Comprehension:
new_list = [expression for item in iterable if condition]
```

| Comprehension Type | Syntax | Example |
| :--- | :--- | :--- |
| **List Comprehension** | `[expr for x in it]` | `[x ** 2 for x in range(5)]` $\rightarrow$ `[0, 1, 4, 9, 16]` |
| **Dict Comprehension** | `{k: v for x in it}` | `{x: x ** 2 for x in range(3)}` $\rightarrow$ `{0: 0, 1: 1, 2: 4}` |
| **Set Comprehension** | `{expr for x in it}` | `{x % 3 for x in range(10)}` $\rightarrow$ `{0, 1, 2}` |"""))

cells.append(code_cell("""# 8.1 Comparing Standard Loop vs List Comprehension
raw_temperatures_c = [0, 15, 20, 25, 30, 35, 40]

# Approach 1: Traditional Loop
fahrenheit_loop = []
for c in raw_temperatures_c:
    f = (c * 9/5) + 32
    fahrenheit_loop.append(round(f, 1))

# Approach 2: List Comprehension
fahrenheit_comp = [round((c * 9/5) + 32, 1) for c in raw_temperatures_c]

print("Loop result         :", fahrenheit_loop)
print("Comprehension result:", fahrenheit_comp)
print("Are results identical?", fahrenheit_loop == fahrenheit_comp)

# Filtering with 'if' condition in List Comprehension
even_squares = [x ** 2 for x in range(1, 15) if x % 2 == 0]
print("\\nSquares of even numbers (1-14):", even_squares)"""))

cells.append(code_cell("""# 8.2 Dictionary and Set Comprehensions
names = ["Alice", "Bob", "Charlie", "Diana", "Evan"]

# Dictionary Comprehension: Map name to name length
name_length_map = {name: len(name) for name in names}
print("Dictionary Comprehension (Name -> Length):")
print(name_length_map)

# Dictionary Comprehension with Filtering: Only names with > 4 characters
long_names_map = {name: len(name) for name in names if len(name) > 4}
print("\\nFiltered Dictionary (Length > 4):")
print(long_names_map)

# Set Comprehension: Extract unique word lengths from a sentence
sentence = "python makes coding elegant readable concise and powerful"
unique_word_lengths = {len(w) for w in sentence.split()}
print(f"\\nUnique word lengths in sentence: {sorted(unique_word_lengths)}")"""))

# ==============================================================================
# SECTION 10: COMMON PITFALLS & BEST PRACTICES
# ==============================================================================
cells.append(md_cell("""## **9. Common Pitfalls, Gotchas & Best Practices**

Mastering loops requires recognizing insidious traps that lead to runtime bugs, performance degradation, or infinite loops.

---

### **Summary of Common Pitfalls:**
| Trap / Pitfall | Problematic Code | Correct Pythonic Code | Why? |
| :--- | :--- | :--- | :--- |
| **Modifying list while iterating** | `for x in lst: lst.remove(x)` | `lst = [x for x in lst if cond]` or `for x in lst[:]:` | Modifying indices while reading skips elements unexpectedly. |
| **C-Style Indexing** | `for i in range(len(items)):` | `for item in items:` or `for i, item in enumerate(items):` | Direct iteration is faster, cleaner, and prevents index errors. |
| **Missing while loop update** | `while i < 10: print(i)` | `while i < 10: print(i); i += 1` | Forgetting to increment causes an **infinite loop**. |
| **Off-by-one with range** | `range(1, 10)` generates 1 to 9 | `range(1, 11)` generates 1 to 10 | The `stop` parameter is always **exclusive**. |
| **Break only exits inner loop** | `break` in nested loop | Use return, flags, or restructure | `break` only terminates the immediate loop enclosing it. |"""))

cells.append(code_cell("""# 9.1 Pitfall: Modifying a List During Iteration
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# WRONG APPROACH:
# for num in numbers:
#     if num % 2 == 0:
#         numbers.remove(num)  # Modifying in-place corrupts internal iterator indices!

# CORRECT APPROACH 1: Iterating over a shallow copy with slice [:]
safe_numbers = numbers.copy()
for num in safe_numbers[:]:
    if num % 2 == 0:
        safe_numbers.remove(num)

print("Original list          :", numbers)
print("Safe removal via slice :", safe_numbers)

# CORRECT APPROACH 2 (Most Pythonic): List Comprehension filtering
odd_numbers_only = [n for n in numbers if n % 2 != 0]
print("Filtering via comp     :", odd_numbers_only)"""))

cells.append(code_cell("""# 9.2 Avoiding C-style range(len())
fruits = ["Apple", "Banana", "Cherry", "Date"]

# UNPYTHONIC (C-style):
print("Unpythonic style:")
for i in range(len(fruits)):
    print(f"Index {i}: {fruits[i]}")

# PYTHONIC STYLE:
print("\\nPythonic style with enumerate():")
for i, fruit in enumerate(fruits):
    print(f"Index {i}: {fruit}")"""))

# ==============================================================================
# SECTION 11: PRACTICAL REAL-WORLD CASE STUDIES
# ==============================================================================
cells.append(md_cell("""## **10. Practical Real-World Problem Solving & Case Studies**

Below are comprehensive real-world applications showcasing loops in practical scenarios:
1. **Case Study 1: Prime Number Analysis & Sieve Logic** (Demonstrating `for-else`)
2. **Case Study 2: Financial Loan Amortization Schedule** (Condition-controlled `while` loop)
3. **Case Study 3: Web Server Log Analysis & Traffic Auditing** (Data parsing, filtering, aggregation)
4. **Case Study 4: Password Security & Entropy Validator** (Character traversal with criteria checks)
5. **Case Study 5: E-Commerce Inventory Reorder Management** (Parallel iteration with `zip` & thresholds)"""))

cells.append(code_cell("""# Case Study 1: Prime Number Finder with 'for-else'
def check_prime(number):
    \"\"\"Checks if a number is prime using the for-else construct.\"\"\"
    if number < 2:
        return False
    
    # Only need to check divisors up to square root of number
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False  # Found a divisor, not prime
    else:
        # Loop finished without finding any divisor -> Prime!
        return True

test_numbers = [2, 3, 4, 17, 21, 29, 49, 97, 100]
prime_list = [num for num in test_numbers if check_prime(num)]

print("--- Prime Number Testing ---")
for num in test_numbers:
    status = "PRIME " if check_prime(num) else "Composite ❌"
    print(f"{num:3d} : {status}")

print(f"\\nIdentified Primes: {prime_list}")"""))

cells.append(code_cell("""# Case Study 2: Financial Loan Amortization Schedule
def generate_amortization_schedule(principal, annual_interest_rate, monthly_payment):
    \"\"\"Simulates monthly loan payoff schedule using a while loop.\"\"\"
    monthly_rate = annual_interest_rate / 12 / 100
    balance = principal
    month = 0
    total_interest_paid = 0.0
    
    print(f"Loan Amount: ₹{principal:,.2f} | Annual Rate: {annual_interest_rate}% | Payment: ₹{monthly_payment:,.2f}/mo")
    print("-" * 68)
    print(f"{'Month':<7} | {'Payment':<12} | {'Interest':<12} | {'Principal':<12} | {'Remaining Balance'}")
    print("-" * 68)
    
    while balance > 0:
        month += 1
        interest_charge = balance * monthly_rate
        total_interest_paid += interest_charge
        
        # In final month, payment might be less than full monthly_payment
        if balance + interest_charge < monthly_payment:
            actual_payment = balance + interest_charge
            principal_paid = balance
            balance = 0.0
        else:
            actual_payment = monthly_payment
            principal_paid = monthly_payment - interest_charge
            balance -= principal_paid
            
        print(f"{month:<7} | ₹{actual_payment:<11,.2f} | ₹{interest_charge:<11,.2f} | ₹{principal_paid:<11,.2f} | ₹{balance:,.2f}")
        
        # Safeguard to prevent excessive loops
        if month >= 360:
            print("Warning: Loan term exceeded 30 years.")
            break
            
    print("-" * 68)
    print(f"🎉 Loan completely paid off in {month} months!")
    print(f"Total Interest Paid: ₹{total_interest_paid:,.2f}")

generate_amortization_schedule(principal=50000, annual_interest_rate=10.0, monthly_payment=9000)"""))

cells.append(code_cell("""# Case Study 3: Web Server Log Analysis & Traffic Auditing
raw_server_logs = [
    "2026-10-06 10:00:15 | 192.168.1.10 | GET /index.html | 200",
    "2026-10-06 10:00:18 | 192.168.1.15 | POST /api/login | 401",
    "2026-10-06 10:00:22 | 192.168.1.20 | GET /dashboard | 200",
    "2026-10-06 10:00:25 | 192.168.1.15 | POST /api/login | 401",
    "2026-10-06 10:00:29 | 192.168.1.15 | POST /api/login | 401",
    "2026-10-06 10:00:33 | 192.168.1.30 | GET /products | 200",
    "2026-10-06 10:00:35 | 192.168.1.40 | GET /checkout | 500",
    "2026-10-06 10:00:40 | 192.168.1.15 | POST /api/login | 200",
]

ip_request_counts = {}
status_code_counts = {}
failed_logins_per_ip = {}

for entry in raw_server_logs:
    timestamp, ip, endpoint, status = [part.strip() for part in entry.split("|")]
    
    # 1. Tally IP requests
    ip_request_counts[ip] = ip_request_counts.get(ip, 0) + 1
    
    # 2. Tally HTTP Status Codes
    status_code_counts[status] = status_code_counts.get(status, 0) + 1
    
    # 3. Detect suspicious brute force activity
    if endpoint == "POST /api/login" and status == "401":
        failed_logins_per_ip[ip] = failed_logins_per_ip.get(ip, 0) + 1

print("--- Web Server Traffic Summary ---")
print("Total Log Records Processed:", len(raw_server_logs))

print("\\nTraffic Distribution by Client IP:")
for ip, count in sorted(ip_request_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"  {ip:<15} : {count} requests")

print("\\nStatus Code Breakdown:")
for code, count in sorted(status_code_counts.items()):
    label = "OK" if code == "200" else "Unauthorized" if code == "401" else "Server Error"
    print(f"  HTTP {code} ({label:<12}): {count} occurrences")

print("\\nSecurity Audit - High Failed Logins:")
for ip, fails in failed_logins_per_ip.items():
    if fails >= 3:
        print(f"  🚨 ALERT: IP {ip} recorded {fails} failed logins! Flagged for security review.")"""))

cells.append(code_cell("""# Case Study 4: Password Security & Entropy Validator
def evaluate_password_strength(password):
    \"\"\"Analyzes password complexity by iterating through its characters.\"\"\"
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    special_characters = "!@#$%^&*()-_=+[]{}|;:,.<>?"
    
    # Iterating over each character
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in special_characters:
            has_special = True
            
    # Calculate score based on met conditions
    passed_criteria = [has_upper, has_lower, has_digit, has_special, len(password) >= 8]
    score = sum(passed_criteria)
    
    if score == 5:
        rating = "Strong 🟢"
    elif score >= 3:
        rating = "Moderate 🟡"
    else:
        rating = "Weak 🔴"
        
    return {
        "password": password,
        "length": len(password),
        "upper": has_upper,
        "lower": has_lower,
        "digits": has_digit,
        "special": has_special,
        "rating": rating
    }

passwords_to_test = ["hello", "Admin2024", "P@ssw0rd!Secure99", "12345678"]

print(f"{'Password':<20} | {'Len':<4} | {'Upper':<5} | {'Lower':<5} | {'Digit':<5} | {'Spec':<5} | {'Strength'}")
print("-" * 65)
for pwd in passwords_to_test:
    res = evaluate_password_strength(pwd)
    print(f"{res['password']:<20} | {res['length']:<4} | {str(res['upper']):<5} | {str(res['lower']):<5} | {str(res['digits']):<5} | {str(res['special']):<5} | {res['rating']}")"""))

cells.append(code_cell("""# Case Study 5: E-Commerce Inventory Reorder Management Engine
product_names = ["Noise-Cancelling Headphones", "Ultra HD Webcam", "Ergonomic Desk Chair", "Mechanical Numpad", "Monitor Light Bar"]
current_stocks = [18, 5, 2, 45, 8]
reorder_thresholds = [15, 10, 5, 20, 10]
reorder_quantities = [30, 25, 10, 50, 20]
unit_costs = [3500.0, 1800.0, 8500.0, 950.0, 1400.0]

print("--- E-Commerce Inventory Reorder Evaluation ---")
print(f"{'Product Name':<30} | {'Stock':<6} | {'Min Limit':<10} | {'Action':<15} | {'Reorder Cost'}")
print("-" * 80)

total_reorder_cost = 0.0
items_to_reorder = 0

for name, stock, threshold, qty, cost in zip(product_names, current_stocks, reorder_thresholds, reorder_quantities, unit_costs):
    if stock < threshold:
        action = f"REORDER (+{qty})"
        order_cost = qty * cost
        total_reorder_cost += order_cost
        items_to_reorder += 1
    else:
        action = "Stock OK "
        order_cost = 0.0
        
    cost_str = f"₹{order_cost:,.2f}" if order_cost > 0 else "-"
    print(f"{name:<30} | {stock:<6} | {threshold:<10} | {action:<15} | {cost_str}")

print("-" * 80)
print(f"Total Products Requiring Restock: {items_to_reorder}")
print(f"Total Procurement Budget Required : ₹{total_reorder_cost:,.2f}")"""))

# ==============================================================================
# SECTION 12: SUMMARY & QUICK REFERENCE SHEET
# ==============================================================================
cells.append(md_cell("""---
### **Summary & Quick Reference Sheet:**

| Construct | Syntax | When to Use | Typical Example |
| :--- | :--- | :--- | :--- |
| **`for` loop** | `for item in iterable:` | When iterating over a known sequence or collection. | `for user in user_list: ...` |
| **`range()`** | `range(start, stop, step)` | When you need an indexed loop or repeating $N$ times. | `for i in range(1, 11): ...` |
| **`while` loop** | `while condition:` | When repetition continues until a dynamic condition changes. | `while balance > 0: ...` |
| **`break`** | `break` | Immediately exit the loop when target condition is met. | `if found: break` |
| **`continue`** | `continue` | Skip remaining statements in current cycle and move to next. | `if invalid: continue` |
| **`pass`** | `pass` | Syntactic placeholder for empty loop block. | `for item in stream: pass` |
| **`for-else`** | `for ... else:` | Run cleanup/fallback only when loop completes without a `break`. | Search patterns without flag variables. |
| **`enumerate()`** | `enumerate(seq, start=0)` | Retrieve both index and value cleanly during iteration. | `for idx, item in enumerate(items):` |
| **`zip()`** | `zip(seq1, seq2)` | Iterate over multiple iterables simultaneously in parallel. | `for name, score in zip(names, scores):` |
| **List Comp** | `[expr for x in it if c]` | Compact Pythonic transformation/filtering of collections. | `[x ** 2 for x in nums if x > 0]` |

---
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
            "version": "3.14.5"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 5
}

output_path = r"c:\Users\sagar\OneDrive\Desktop\python_practise_imarticus\loops.ipynb"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)

print(f"Successfully generated {output_path} with {len(cells)} cells.")
