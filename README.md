# Calculator
Enhanced Python Calculator Project developed during a Gen AI &amp; Python Internship. 
Started from a basic calculator task and gradually improved it by implementing Match-Case Statements, Functions, Exception Handling, and Dictionary-Based Function Mapping to explore different programming approaches in Python.

# Enhanced Python Calculator Project

## 📌 Project Background

During my Gen AI & Python Internship, I was assigned a basic calculator project as a learning task.

The initial objective was to create a calculator capable of performing arithmetic operations such as Addition, Subtraction, Multiplication, Division, Floor Division, and Exponentiation.

Instead of stopping at a simple implementation, I enhanced the project by creating three different versions of the calculator using different Python programming concepts.

This project demonstrates multiple approaches to solving the same problem and helped me strengthen my understanding of Python programming concepts such as Match-Case Statements, Functions, Dictionary Mapping, Exception Handling, and Modular Programming.

### Concepts Used

* Match-Case Statements
* Functions
* Dictionary Mapping
* Exception Handling
* Loops
* User Input Handling
* Code Reusability

---

# 📸 Project Output

<p align = "center">
<img src = "C:\Users\admin\OneDrive\Documents\Python Project\Output.png" alt = "Calculator Output" width = "600">
</p>

### Output Explanation

In the above example:

* First Number = 5
* Second Number = 2
* Operator = *

The calculator performs multiplication:

5 × 2 = 10

Output:

```text
Product is :- 10
```

After displaying the result, the program asks the user whether they want to continue the calculation.

```text
You want to continue Calculation if Yes type (Y) else type N for No (Y/N) :- n
```

Since the user entered **N**, the program terminated successfully.

---

# 🚀 Project Implementations

This project contains three different implementations of a calculator.

## 1️⃣ Calculator Using Match-Case

**File:** `Calculator.py`

### Description

This version uses Python's Match-Case statement to select and execute arithmetic operations based on the operator entered by the user.

### Features

* Match-Case Statement
* Division by Zero Handling
* Continuous Calculations
* Clean Control Flow

### Working

The operator entered by the user is matched against available cases:

```python
match(op):
    case "+":
    case "-":
    case "*":
    case "/":
    case "//":
    case "**":
```

The corresponding arithmetic operation is executed and the result is displayed.

---

## 2️⃣ Calculator Using Functions & If-Else

**File:** `Calculator_program2.py`

### Description

This version uses separate functions for each arithmetic operation and calls them using If-Else conditions.

### Features

* Modular Programming
* Reusable Functions
* Easy to Understand
* Better Code Organization

### Working

Each operation is defined inside a separate function:

```python
def add(a,b):
def sub(a,b):
def mul(a,b):
def div(a,b):
```

The user-selected operator is checked through If-Else conditions and the appropriate function is called.

### Advantages

* Improves code readability
* Functions can be reused elsewhere
* Easy maintenance

---

## 3️⃣ Calculator Using Dictionary Mapping

**File:** `Calculator_program3.py`

### Description

This version uses Dictionary-Based Function Mapping (Function Dispatch Technique).

Instead of writing long If-Else chains, operators are stored inside a dictionary and mapped directly to their corresponding functions.

### Features

* Dictionary Mapping
* Function Dispatching
* Cleaner Code Structure
* Easy Scalability

### Working

```python
operators = {
    "+" : add,
    "-" : sub,
    "*" : mul,
    "**" : exp,
    "/" : div,
    "//" : flt
}
```

When the user enters an operator, the dictionary directly calls the required function.

### Advantages

* Eliminates long If-Else statements
* More scalable
* Professional Python coding approach

---

# 🎯 Learning Outcomes

Through this project, I learned:

* Match-Case Statements in Python
* Function Creation and Reusability
* Dictionary-Based Function Dispatch
* User Input Handling
* Looping Concepts
* Exception Handling
* Clean Code Practices

---

# 👨‍💻 Author

**Rohit Rathod**

Diploma in Computer Engineering

Gen AI & Python Intern

Aspiring Python Developer | Ai Enthusiast
