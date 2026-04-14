# cdflang_677351

## 📌 Overview
cdflang_677351 is a mini-language interpreter prototype implemented in Python.  
It demonstrates core concepts of programming language design, including:

- Tokenization (lexical analysis)
- Parsing (syntax analysis)
- Symbol table construction
- Execution/simulation of program semantics
- Error handling and robustness

This system processes a custom prefix-style mini-language and executes it step-by-step.

---

## 👤 Student Details

- Registration Number: 677351  
- Fingerprint (CDF): 1321132  
- Tag: jogu  
- Implementation Language: Python  
- Domain: CustomLang  

---

## 🔢 Personalized Constants

The interpreter uses the following personalized constants:
K1 = 17
K2 = 13
K3 = 15
K4 = 11
THRESHOLD = 17
WEIGHT = 7
TAG = jogu

These constants are used in:
- the sample program,
- execution logic (e.g., conditional checks),
- and output display.

---

## ⚙️ System Architecture

### 1. Front-End Processing
The system performs:

- **Tokenization**  
  Converts the input program into a list of tokens.

- **Parsing**  
  Converts tokens into a structured parse tree (AST-like nested lists).

✔ Supports multi-line programs  
✔ Produces both token stream and parse tree  

---

### 2. Symbol Table and Scope Model

The interpreter maintains a **symbol table** to track:

- Variable names
- Function names
- Values
- Scope information

#### Scope Behavior:
- Global scope for variables
- Temporary local scope during function calls
- Scope restoration after function execution

#### Example Output:
Name: x | Value: 17 | Scope: global

---

### 3. Execution Engine

The interpreter evaluates the parsed program using a recursive execution model.

#### ✔ Declaration / Binding
(let x 17)

#### ✔ Expression Evaluation
(add x y)
(sub x y)
(mul x y)
(div x y)


#### ✔ Assignment / State Update
- Variables are stored and updated in the symbol table.

---

### 4. Control Structures

#### ✔ Selection (if)
(if condition true_branch false_branch)
- Uses THRESHOLD for decision logic

#### ✔ Repetition (while)
(while condition body)
- Includes infinite loop protection

---

### 5. Abstraction Mechanism

#### ✔ Function Definition
(func inc n (add n 7))

#### ✔ Function Call
(call inc z)

- Functions are stored in the symbol table
- Local scope is created during execution

---

### 6. Error Handling

The interpreter detects and reports:

- Syntax errors (e.g., missing brackets)
- Undefined variables (scope errors)
- Division by zero (runtime error)
- Infinite loops (robustness protection)

---

#Sample Program
(let x 17)
(let y 13)
(let z (add x y))
(func inc n (add n 7))
(if z (call inc z) (sub z 7))

### ✔ Features Used:
- 3 variables (x, y, z)
- Arithmetic expressions
- Function definition and call
- Selection construct
- Personalized constants

---

## ❌ Negative Test Cases

### 1. Syntax Error
(let x 5
→ Error: Unexpected EOF

---

### 2. Scope Error
(add a 5)
→ Error: Undefined variable: a

---

### 3. Runtime Error
(div 5 0)
→ Error: Division by zero

---

##  How to Run

### Requirements:
- Python 3.x installed

### Steps:
1. Open terminal in project folder
2. Run: CDFLang_677351 prototype.py


---

##  Output Includes

- Token stream
- Parse tree
- Execution result
- Symbol table
- Error messages
- Signature line

---

##  Integrity Signature

---

## ✅ Requirements Coverage

| Requirement | Status |
|------------|--------|
| Front-End Processing | ✔ Completed |
| Symbol Table | ✔ Completed |
| Execution Engine | ✔ Completed |
| Control Structures | ✔ Completed |
| Abstraction | ✔ Completed |
| Error Handling | ✔ Completed |
| Negative Tests | ✔ Completed |
| Documentation | ✔ Completed |

---

# Conclusion

This project successfully implements a functional mini-language interpreter with:

- Full execution pipeline (token → parse → execute)
- Symbol table and scope handling
- Control flow and abstraction
- Robust error detection

It satisfies all the requirements of the assignment and demonstrates practical understanding of programming language implementation.

