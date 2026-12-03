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
                # Create a persistent local environment or run in isolated namespace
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
cells.append(md_cell("""# **Python Conditional Statements (Decision Making & Control Flow)**

In computer programming, **conditional statements** (also known as *selection structures* or *decision-making constructs*) allow a program to evaluate one or more conditions and determine which block of instructions to execute based on whether that condition is **`True`** or **`False`**.

Without conditional statements, a program executes sequentially from top to bottom in a fixed linear fashion. Conditional statements empower programs to think, branch, validate inputs, handle exceptions, and implement business logic.

---

### **Visual Infographic Guide:**
<div align="center">
  <img src="python_conditional_statements.jpg" alt="Python Conditional Statements Flowchart & Decision Making Guide" width="950"/>
</div>

---

### **Key Decision-Making Constructs in Python:**
1. **Simple `if` Statement**: Executes a block only if a condition is met.
2. **`if-else` Statement**: Chooses between two mutually exclusive alternatives.
3. **`if-elif-else` Ladder**: Evaluates multiple conditions sequentially until one matches.
4. **Nested `if` Statements**: Places decision structures inside other decision structures for hierarchical logic.
5. **Short-hand `if` & Ternary Operator**: Compact, one-line syntax for quick conditional expressions.
6. **Compound Conditions**: Combines multiple boolean tests using `and`, `or`, and `not`.
7. **The `pass` Statement**: Syntactic placeholder for future code or no-op branches.
8. **Structural Pattern Matching (`match-case`)**: Modern, expressive decision engine introduced in Python 3.10+."""))

# ==============================================================================
# SECTION 2: INDENTATION & TRUTHY VS FALSY
# ==============================================================================
cells.append(md_cell("""## **1. Fundamentals: Indentation and Truth Value Testing**

### **A. Indentation in Python (Code Blocks)**
Unlike languages such as C, C++, Java, or JavaScript that rely on curly braces `{}` to define code scope, Python uses **indentation (whitespace)**.

- **Standard**: PEP 8 prescribes **4 spaces** per indentation level (do not mix tabs and spaces).
- **The Colon (`:`)**: Every conditional header line (`if`, `elif`, `else`) **must end with a colon**. The statements belonging to that branch follow on the next lines, indented by 4 spaces.
- **Block Termination**: An unindented line signals the end of the conditional block.

---

### **B. Truthy vs Falsy Values**
In Python, every object has an inherent boolean value when placed in a conditional context (`if object:`).

| Value Category | **Falsy Values** (Evaluate to `False`) | **Truthy Values** (Evaluate to `True`) |
| :--- | :--- | :--- |
| **Booleans** | `False` | `True` |
| **Numeric Zeros** | `0`, `0.0`, `0j`, Decimal `0`, Fraction `0` | Any non-zero number (`1`, `-25`, `3.14`, `100`) |
| **Sequences & Strings** | Empty string `""`, empty list `[]`, empty tuple `()` | Any non-empty string (`"hello"`, `" "`), non-empty list `[1, 2]` |
| **Mappings & Sets** | Empty dict `{}`, empty set `set()` | Non-empty dictionary `{"a": 1}`, non-empty set `{10, 20}` |
| **Special Constants** | `None` | Any initialized object instance |"""))

cells.append(code_cell("""# 1. Understanding Truthy and Falsy Values in Python
test_values = [
    False, True,
    0, 42, -15, 0.0,
    "", "Python", " ",
    [], [10, 20],
    {}, {"language": "Python"},
    None
]

print(f"{'Value':<25} | {'Type':<15} | {'Boolean Evaluation'}")
print("-" * 65)

for val in test_values:
    val_repr = repr(val)
    print(f"{val_repr:<25} | {type(val).__name__:<15} | {bool(val)}")"""))

cells.append(code_cell("""# Pythonic condition checking without explicit comparisons
user_cart = ["Laptop", "Mouse Pad"]
discount_code = ""

# Instead of 'if len(user_cart) > 0:' write:
if user_cart:
    print(f"Cart has {len(user_cart)} items. Ready for checkout!")

# Instead of 'if discount_code == "":' write:
if not discount_code:
    print("No discount code applied. Standard pricing applies.")"""))

# ==============================================================================
# SECTION 3: THE SIMPLE IF STATEMENT
# ==============================================================================
cells.append(md_cell("""## **2. The Simple `if` Statement**

The simple `if` statement is the most fundamental decision-making structure. It tests a condition:
- If the condition is **`True`**, the indented block executes.
- If the condition is **`False`**, Python skips the indented block and resumes execution at the first statement after the block.

---

### **Syntax:**
```python
if condition:
    # Code executed only when condition is True
# Code outside the if statement (always executes)
```

| Component | Purpose |
| :--- | :--- |
| `if` | Python keyword initiating the conditional statement. |
| `condition` | A boolean expression that evaluates to `True` or `False`. |
| `:` | Required syntax delimiter indicating the start of the indented suite. |
| Indented block | One or more statements executed if and only if `condition` is `True`. |"""))

cells.append(code_cell("""# 2. Simple 'if' Statement Examples
age = 20

print("Program started.")

if age >= 18:
    print(f"Eligible to vote! (Age: {age})")
    print("Please carry your official ID card to the voting booth.")

print("Program continued past the if statement.\\n")

# Example where condition is False:
temperature = 22
if temperature > 35:
    print("It's a scorching hot day! Stay hydrated.")  # This will NOT print

print(f"Current temperature is {temperature}°C. Have a nice day!")"""))

# ==============================================================================
# SECTION 4: THE IF-ELSE STATEMENT
# ==============================================================================
cells.append(md_cell("""## **3. The `if-else` Statement**

When a problem requires a **two-way decision** (a binary fork in execution), the `if-else` statement is used.
- If the condition evaluates to **`True`**, the `if` body executes.
- If the condition evaluates to **`False`**, the `else` body executes.
- **Guarantee**: Exactly one of the two blocks will execute—never both, never neither.

---

### **Syntax:**
```python
if condition:
    # Executed if condition is True
else:
    # Executed if condition is False
```

| Condition State | Block Executed | Block Skipped |
| :---: | :---: | :---: |
| `True` | `if` body | `else` body |
| `False` | `else` body | `if` body |"""))

cells.append(code_cell("""# 3. 'if-else' Statement: Even or Odd Checker
number = 27

if number % 2 == 0:
    print(f"{number} is an EVEN number.")
else:
    print(f"{number} is an ODD number.")"""))

cells.append(code_cell("""# 3. 'if-else' Statement: User Authentication Check
stored_username = "admin"
stored_password_hash = "secret@123"

entered_username = "admin"
entered_password = "secret@123"

if entered_username == stored_username and entered_password == stored_password_hash:
    print(" Access Granted: Welcome back, Administrator!")
    print("Redirecting to your secure dashboard...")
else:
    print("❌ Access Denied: Invalid credentials provided.")
    print("Please check your username and password.")"""))

# ==============================================================================
# SECTION 5: THE IF-ELIF-ELSE LADDER
# ==============================================================================
cells.append(md_cell("""## **4. The `if-elif-else` Ladder (Multi-way Branching)**

When an application must test across **multiple alternatives**, chaining `if` and `else` with `elif` (short for *else if*) creates a clean, readable decision ladder.

---

### **How the Evaluation Order Works:**
1. Python evaluates `condition_1` in the `if` statement.
2. If `True`, its block executes, and **the entire remainder of the ladder is immediately bypassed**.
3. If `False`, Python tests `condition_2` in the first `elif`.
4. This continues sequentially down the ladder.
5. If **none** of the conditions evaluate to `True`, the final `else` block (catch-all default) executes.

---

### **Syntax:**
```python
if condition_1:
    # Executes if condition_1 is True
elif condition_2:
    # Executes if condition_1 is False AND condition_2 is True
elif condition_3:
    # Executes if preceding conditions are False AND condition_3 is True
else:
    # Executes if all preceding conditions are False
```

| Grade Category | Marks Range |
| :---: | :---: |
| **A+ (Distinction)** | 90 to 100 |
| **A (First Class)** | 80 to 89 |
| **B (Second Class)** | 70 to 79 |
| **C (Pass)** | 50 to 69 |
| **F (Fail)** | Below 50 |"""))

cells.append(code_cell("""# 4. 'if-elif-else' Ladder: Student Grade Evaluation System
score = 85

if score >= 90:
    grade = "A+"
    remarks = "Outstanding performance! Distinction awarded."
elif score >= 80:
    grade = "A"
    remarks = "Excellent work! First class."
elif score >= 70:
    grade = "B"
    remarks = "Good effort. Second class."
elif score >= 50:
    grade = "C"
    remarks = "Passing grade. Room for improvement."
elif score >= 0:
    grade = "F"
    remarks = "Failed. Please meet the academic counselor."
else:
    grade = "Invalid"
    remarks = "Error: Score cannot be negative."

print(f"Student Score: {score}")
print(f"Assigned Grade: {grade}")
print(f"Remarks: {remarks}")"""))

cells.append(code_cell("""# 4. 'if-elif-else' Ladder: Traffic Light Controller
signal_color = "Yellow"

# Normalize string to handle case variations
signal = signal_color.strip().lower()

if signal == "red":
    action = "STOP! Do not cross the intersection."
elif signal == "yellow" or signal == "amber":
    action = "CAUTION: Prepare to stop or clear the junction safely."
elif signal == "green":
    action = "GO: Proceed ahead maintaining safe speed."
else:
    action = "FAULT: Malfunctioning signal. Treat as a 4-way stop."

print(f"Signal: {signal_color} -> Action: {action}")"""))

# ==============================================================================
# SECTION 6: NESTED CONDITIONAL STATEMENTS
# ==============================================================================
cells.append(md_cell("""## **5. Nested Conditional Statements (`nested if`)**

A **nested conditional** occurs when an `if`, `if-else`, or `if-elif-else` block is placed inside the body of another conditional statement.

---

### **When to Use Nested Conditionals:**
- When a decision depends on a **prerequisite condition**. For instance:
  - You only check an account balance *after* the customer's PIN has been validated.
  - You only verify course enrollment prerequisites *after* validating student matriculation status.

---

### **Syntax:**
```python
if primary_condition:
    # Primary level passes
    if secondary_condition:
        # Both primary and secondary are True
    else:
        # Primary is True, but secondary is False
else:
    # Primary condition failed (secondary is never evaluated)
```"""))

cells.append(code_cell("""# 5. Nested 'if': Real-World ATM Withdrawal Flow
account_balance = 25000.00
correct_pin = 1234
entered_pin = 1234
withdrawal_amount = 8000.00
daily_atm_limit = 20000.00

print("--- Welcome to National Bank ATM ---")

# Level 1: Verify PIN
if entered_pin == correct_pin:
    print(" PIN Verified successfully.")
    
    # Level 2: Check ATM Daily Withdrawal Limit
    if withdrawal_amount <= daily_atm_limit:
        
        # Level 3: Check Available Account Balance
        if withdrawal_amount <= account_balance:
            account_balance -= withdrawal_amount
            print(f" Please collect your cash: ₹{withdrawal_amount:,.2f}")
            print(f" Remaining Account Balance: ₹{account_balance:,.2f}")
        else:
            print("❌ Transaction Declined: Insufficient balance in account.")
            print(f"   Available: ₹{account_balance:,.2f} | Requested: ₹{withdrawal_amount:,.2f}")
            
    else:
        print(f"❌ Transaction Declined: Exceeds daily ATM limit of ₹{daily_atm_limit:,.2f}")
        
else:
    print("❌ Transaction Blocked: Incorrect PIN entered.")"""))

# ==============================================================================
# SECTION 7: SHORTHAND IF & TERNARY OPERATOR
# ==============================================================================
cells.append(md_cell("""## **6. Shorthand `if` & The Ternary Operator (Conditional Expressions)**

Python provides concise one-line syntax forms for simple conditional statements to improve code readability and eliminate boilerplate.

---

### **A. Shorthand `if` (One-liner)**
If an `if` block consists of only a single statement, it can be written on the same line as the condition:
```python
if condition: statement
```

---

### **B. Ternary Operator (Conditional Expression)**
Python's ternary operator evaluates to one of two expressions based on a condition:
```python
variable = value_if_true if condition else value_if_false
```

| Construct | Multi-line Equivalent | Ternary Shorthand |
| :--- | :--- | :--- |
| **Syntax** | `if cond:`<br>&nbsp;&nbsp;&nbsp;&nbsp;`x = A`<br>`else:`<br>&nbsp;&nbsp;&nbsp;&nbsp;`x = B` | `x = A if cond else B` |
| **Nature** | Statement block (does not return a value) | Expression (evaluates and returns a value) |"""))

cells.append(code_cell("""# 6. Shorthand 'if' and Ternary Operator
# A. Shorthand one-line if
score = 92
if score >= 90: print("Distinction Achieved!")

# B. Ternary operator for assignment
num = 14
parity = "Even" if num % 2 == 0 else "Odd"
print(f"The number {num} is {parity}.")

# C. Ternary in string formatting
is_logged_in = True
status_badge = "Online 🟢" if is_logged_in else "Offline ⚪"
print(f"User Status: {status_badge}")

# D. Finding Maximum of two values inline
x, y = 45, 78
max_val = x if x > y else y
print(f"Between {x} and {y}, the maximum is {max_val}.")

# E. Safe division guard with ternary
numerator = 100
denominator = 0
result = (numerator / denominator) if denominator != 0 else "Division by Zero Error!"
print("Division result:", result)"""))

# ==============================================================================
# SECTION 8: COMBINING CONDITIONS WITH LOGICAL OPERATORS
# ==============================================================================
cells.append(md_cell(r"""## **7. Combining Conditions with Logical Operators (`and`, `or`, `not`)**

Real-world business logic often requires evaluating multiple conditions simultaneously. Python uses words instead of symbolic operators:

| Operator | Meaning | Truth Condition | Short-Circuit Evaluation |
| :---: | :---: | :--- | :--- |
| `and` | Logical AND | `True` only if **both** operands are `True` | If first condition is `False`, Python stops immediately. |
| `or` | Logical OR | `True` if **at least one** operand is `True` | If first condition is `True`, Python stops immediately. |
| `not` | Logical NOT | Inverts the truth value (`True` $\rightarrow$ `False`) | Unary operator reversing boolean state. |

---

### **Short-Circuit Evaluation in Practice:**
Short-circuit evaluation is a performance optimization and safety mechanism:
- In `A and B`, if `A` is `False`, `B` is **never evaluated** because the entire expression cannot possibly be `True`.
- In `A or B`, if `A` is `True`, `B` is **never evaluated** because the entire expression is already known to be `True`.
- **Safety Example**: `if denominator != 0 and (total / denominator) > 10:` will never throw a `ZeroDivisionError` because the right-hand division is skipped whenever `denominator == 0`!"""))

cells.append(code_cell("""# 7. Logical Operators & Short-Circuit Safety Demonstration
# Example 1: Job Applicant Eligibility
applicant_age = 26
has_master_degree = True
experience_years = 3
has_criminal_record = False

is_eligible = (
    (applicant_age >= 21)
    and (has_master_degree or experience_years >= 5)
    and (not has_criminal_record)
)

print("Applicant Evaluation:")
print(f"- Age: {applicant_age}")
print(f"- Advanced Degree: {has_master_degree}")
print(f"- Experience: {experience_years} years")
print(f"- Clean Record: {not has_criminal_record}")
print(f"==> Eligible for Senior Position: {is_eligible}\\n")

# Example 2: Short-circuit preventing ZeroDivisionError
total_sales = 50000
num_transactions = 0

# The right side (total_sales / num_transactions) is NEVER executed when num_transactions is 0
if num_transactions > 0 and (total_sales / num_transactions) > 1000:
    print("Average sale is healthy!")
else:
    print("Safely handled 0 transactions without crashing with ZeroDivisionError.")"""))

# ==============================================================================
# SECTION 9: THE PASS STATEMENT IN CONDITIONALS
# ==============================================================================
cells.append(md_cell("""## **8. The `pass` Statement in Conditionals**

In Python, code blocks cannot be empty. If an `if` or `else` block has no statements inside, Python raises an `IndentationError: expected an indented block`.

The `pass` statement is a **null statement (no-op)**:
- Python executes it, but **nothing happens**.
- It serves as a syntactic placeholder during prototyping, debugging, or when you explicitly want to ignore a condition while keeping code structurally valid.

---

### **Syntax:**
```python
if condition:
    pass  # Placeholder: Implementation will be added later
else:
    # Alternative logic
```"""))

cells.append(code_cell("""# 8. Using 'pass' as a syntactic placeholder
http_status = 200

if http_status == 200:
    # Request succeeded, no special corrective action required
    pass
elif http_status == 404:
    print("Resource Not Found. Logged to monitor.")
elif http_status == 500:
    print("Internal Server Error! Trigger alerts.")
else:
    print("Unknown status code.")

print(f"Handled HTTP Status: {http_status} without error.")"""))

# ==============================================================================
# SECTION 10: PATTERN MATCHING (MATCH-CASE)
# ==============================================================================
cells.append(md_cell("""## **9. Modern Pattern Matching (`match-case` in Python 3.10+)**

Introduced in **Python 3.10** (PEP 634), the `match-case` construct provides a modern, structured alternative to long, repetitive `if-elif-else` ladders (analogous to `switch-case` in C/Java, but significantly more powerful).

---

### **Key Features:**
- **Literal Matching**: Matches specific values (`case 200:`).
- **Wildcard (`case _`)**: Acts like an `else` default block (matches anything that wasn't caught).
- **Or Patterns (`|`)**: Combines multiple matching possibilities on a single line (`case 401 | 403:`).
- **Guards (`if`)**: Adds an additional conditional clause to a case branch (`case n if n > 0:`).

---

### **Syntax:**
```python
match subject:
    case pattern_1:
        # Block 1
    case pattern_2 | pattern_3:
        # Block 2
    case pattern_4 if guard_condition:
        # Block 3
    case _:
        # Default fallback
```"""))

cells.append(code_cell("""# 9. Modern Pattern Matching with 'match-case'
def handle_api_status(status_code):
    match status_code:
        case 200 | 201:
            return " OK / Created: Request succeeded."
        case 400:
            return " Bad Request: Check request parameters."
        case 401 | 403:
            return "⛔ Unauthorized / Forbidden: Access denied."
        case 404:
            return "🔍 Not Found: The requested resource does not exist."
        case 500 | 502 | 503:
            return "💥 Server Error: Back-end failure."
        case code if code >= 600:
            return f"❓ Unofficial error code: {code}"
        case _:
            return f"ℹ️ Status code {status_code} received."

# Testing diverse status codes
test_codes = [200, 401, 404, 503, 750]
for code in test_codes:
    print(f"Status {code} -> {handle_api_status(code)}")"""))

# ==============================================================================
# SECTION 11: COMMON PITFALLS & BEST PRACTICES
# ==============================================================================
cells.append(md_cell("""## **10. Common Pitfalls, Gotchas & Best Practices**

Mastering conditional statements requires understanding the frequent syntax traps and adopting clean Pythonic idioms.

---

### **Summary of Common Pitfalls:**
| Trap / Pitfall | Incorrect / Unpythonic Code | Correct Pythonic Code | Why? |
| :--- | :--- | :--- | :--- |
| **`=` vs `==`** | `if x = 10:` | `if x == 10:` | `=` is assignment, `==` is equality test. (`=` in `if` causes a `SyntaxError`). |
| **Explicit Boolean Comparison** | `if is_valid == True:` | `if is_valid:` | Redundant comparison; boolean variables evaluate directly. |
| **Checking Empty Collections** | `if len(items) == 0:` | `if not items:` | Python treats empty collections as `False` (falsy) naturally. |
| **Chained Comparisons** | `if x >= 10 and x <= 20:` | `if 10 <= x <= 20:` | Python supports clean chained relational comparisons. |
| **Float Equality** | `if (0.1 + 0.2) == 0.3:` | `if math.isclose(0.1 + 0.2, 0.3):` | Floating-point binary representation precision errors. |"""))

cells.append(code_cell("""# 10. Demonstrating Pythonic Best Practices
import math

# A. Chained Comparisons (Clean mathematical notation)
age = 25
if 18 <= age <= 60:
    print(f"Age {age} falls comfortably within standard working age (18 - 60).")

# B. Floating Point Precision Pitfall
val1 = 0.1 + 0.2
val2 = 0.3

print(f"Does 0.1 + 0.2 == 0.3? {val1 == val2}")       # False due to IEEE 754 float representation!
print(f"Actual sum of 0.1 + 0.2: {val1:.17f}")
print(f"math.isclose(0.1 + 0.2, 0.3)? {math.isclose(val1, val2)}")  # True! Always use math.isclose()"""))

# ==============================================================================
# SECTION 12: REAL-WORLD PROBLEM SOLVING & CASE STUDIES
# ==============================================================================
cells.append(md_cell("""## **11. Practical Real-World Problem Solving & Case Studies**

Below are comprehensive real-world applications showcasing conditional logic in practical scenarios:
1. **Case Study 1: Complete Leap Year Calculation Engine**
2. **Case Study 2: Body Mass Index (BMI) Health Classifier**
3. **Case Study 3: E-Commerce Smart Discount & Dynamic Shipping Engine**
4. **Case Study 4: Interactive Arithmetic Calculator with Operation Validation**"""))

cells.append(code_cell("""# Case Study 1: Leap Year Calculator
# Rules of Gregorian Calendar:
# 1. A year is a leap year if divisible by 4.
# 2. BUT if it is divisible by 100, it is NOT a leap year UNLESS:
# 3. It is ALSO divisible by 400.

def check_leap_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return True, f"{year} IS a Leap Year (366 days)."
    else:
        return False, f"{year} is NOT a Leap Year (365 days)."

sample_years = [2000, 2024, 1900, 2026, 2028]
print("--- Leap Year Analysis ---")
for y in sample_years:
    _, msg = check_leap_year(y)
    print(msg)"""))

cells.append(code_cell("""# Case Study 2: Body Mass Index (BMI) Health Classifier
# Formula: BMI = weight (kg) / (height (m) ** 2)

def evaluate_bmi(weight_kg, height_meters):
    if height_meters <= 0 or weight_kg <= 0:
        return "Invalid input measurements."
        
    bmi = weight_kg / (height_meters ** 2)
    
    if bmi < 18.5:
        category = "Underweight"
        advice = "Consider consulting a nutritionist for a calorie-dense balanced diet."
    elif bmi < 24.9:
        category = "Normal Weight"
        advice = "Great job! Maintain your current healthy lifestyle and balanced diet."
    elif bmi < 29.9:
        category = "Overweight"
        advice = "Incorporate regular aerobic exercise and mindful portion control."
    elif bmi < 34.9:
        category = "Obesity (Class I)"
        advice = "Consult a healthcare provider for personalized medical guidance."
    else:
        category = "Severe Obesity (Class II/III)"
        advice = "Medical supervision and lifestyle interventions strongly recommended."
        
    return bmi, category, advice

patients = [
    ("Aarav", 55.0, 1.75),
    ("Priya", 68.0, 1.65),
    ("Rohan", 92.0, 1.78),
]

print(f"{'Patient':<10} | {'BMI':<6} | {'Category':<15} | {'Health Recommendation'}")
print("-" * 80)
for name, wt, ht in patients:
    b, cat, adv = evaluate_bmi(wt, ht)
    print(f"{name:<10} | {b:<6.2f} | {cat:<15} | {adv}")"""))

cells.append(code_cell("""# Case Study 3: E-Commerce Smart Discount & Dynamic Shipping Engine
def calculate_order_total(cart_value, is_premium_member=False, coupon=""):
    print(f"Initial Cart Value : ₹{cart_value:,.2f}")
    
    # 1. Tiered Volume Discount
    if cart_value >= 10000:
        volume_discount_pct = 15
    elif cart_value >= 5000:
        volume_discount_pct = 10
    elif cart_value >= 2000:
        volume_discount_pct = 5
    else:
        volume_discount_pct = 0
        
    discount_amount = cart_value * (volume_discount_pct / 100)
    subtotal = cart_value - discount_amount
    print(f"Volume Discount    : -₹{discount_amount:,.2f} ({volume_discount_pct}%)")
    
    # 2. Coupon Validation
    coupon_discount = 0.0
    if coupon.upper() == "SAVE500":
        if subtotal >= 3000:
            coupon_discount = 500.0
            subtotal -= coupon_discount
            print("Coupon Applied     : -₹500.00 (SAVE500)")
        else:
            print("Coupon Skipped     : SAVE500 requires minimum subtotal of ₹3,000")
            
    # 3. Dynamic Shipping Calculation
    # Free shipping for Premium members or orders >= ₹1,500
    if is_premium_member or subtotal >= 1500:
        shipping_fee = 0.0
        shipping_note = "Free Shipping (Eligible order/membership)"
    else:
        shipping_fee = 150.0
        shipping_note = "Standard Shipping (₹150 fee)"
        
    print(f"Shipping Fee       : ₹{shipping_fee:,.2f} ({shipping_note})")
    
    final_payable = subtotal + shipping_fee
    print(f"Total Amount Due   : ₹{final_payable:,.2f}")
    print("-" * 45)
    return final_payable

# Testing Order Scenarios
print("--- Order Scenario A (Standard User, Small Cart) ---")
calculate_order_total(cart_value=1200, is_premium_member=False)

print("\\n--- Order Scenario B (Premium Member, Medium Cart with Coupon) ---")
calculate_order_total(cart_value=6000, is_premium_member=True, coupon="SAVE500")"""))

cells.append(code_cell("""# Case Study 4: Calculator with Operation Validation
def execute_calculation(num1, num2, operation):
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            return "Error: Cannot divide by zero!"
    elif operation == "//":
        if num2 != 0:
            result = num1 // num2
        else:
            return "Error: Cannot floor-divide by zero!"
    elif operation == "%":
        if num2 != 0:
            result = num1 % num2
        else:
            return "Error: Cannot take modulus with zero!"
    elif operation == "**":
        result = num1 ** num2
    else:
        return f"Error: Unsupported operator '{operation}'"
        
    return f"{num1} {operation} {num2} = {result}"

test_calculations = [
    (25, 4, "+"),
    (50, 15, "-"),
    (12, 8, "*"),
    (100, 8, "/"),
    (100, 8, "//"),
    (100, 8, "%"),
    (2, 10, "**"),
    (50, 0, "/")
]

print("--- Calculator Test Suite ---")
for n1, n2, op in test_calculations:
    print(execute_calculation(n1, n2, op))"""))

cells.append(md_cell("""---
### **Summary & Quick Reference Sheet:**

| Construct | Syntax | When to Use |
| :--- | :--- | :--- |
| **`if`** | `if condition:` | Execute code only when a condition is met. |
| **`if-else`** | `if condition:`<br>&nbsp;&nbsp;&nbsp;&nbsp;`...`<br>`else:`<br>&nbsp;&nbsp;&nbsp;&nbsp;`...` | Choose between two alternative execution paths. |
| **`if-elif-else`** | `if c1:`<br>&nbsp;&nbsp;&nbsp;&nbsp;`...`<br>`elif c2:`<br>&nbsp;&nbsp;&nbsp;&nbsp;`...`<br>`else:`<br>&nbsp;&nbsp;&nbsp;&nbsp;`...` | Choose between 3 or more alternative conditions sequentially. |
| **Nested `if`** | `if c1:`<br>&nbsp;&nbsp;&nbsp;&nbsp;`if c2:` | Multi-tiered decision making with dependent conditions. |
| **Ternary Operator** | `val_true if cond else val_false` | Concise single-line conditional assignments and expressions. |
| **`match-case`** | `match val:`<br>&nbsp;&nbsp;&nbsp;&nbsp;`case p1: ...` | Modern pattern matching (Python 3.10+) for cleaner dispatching. |
| **`pass`** | `pass` | Syntactic placeholder for empty code blocks. |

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

output_path = r"c:\Users\sagar\OneDrive\Desktop\python_practise_imarticus\conditional_statements.ipynb"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)

print(f"Successfully generated {output_path} with {len(cells)} cells.")
