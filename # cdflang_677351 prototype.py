# cdflang_677351
# Upgraded multi-line mini-language interpreter

# Personalized constants
K1 = 17
K2 = 13
K3 = 15
K4 = 11
THRESHOLD = 17
WEIGHT = 7
TAG = "jogu"

# ---------------- TOKENIZER ----------------

def tokenize(program):
    return program.replace('(', ' ( ').replace(')', ' ) ').split()

# ---------------- PARSER ----------------

def parse(tokens):
    def parse_expr():
        if len(tokens) == 0:
            raise SyntaxError("Unexpected EOF")
        token = tokens.pop(0)
        if token == '(':
            lst = []
            while tokens[0] != ')':
                lst.append(parse_expr())
            tokens.pop(0)
            return lst
        elif token == ')':
            raise SyntaxError("Unexpected )")
        else:
            try:
                return int(token)
            except:
                return token

    program = []
    while tokens:
        program.append(parse_expr())
    return program

# ---------------- SYMBOL TABLE ----------------

symbol_table = {}

# ---------------- EXECUTION ENGINE ----------------

def eval_expr(expr):
    if isinstance(expr, int):
        return expr

    if isinstance(expr, str):
        if expr in symbol_table:
            return symbol_table[expr]
        else:
            raise NameError(f"Undefined variable: {expr}")

    op = expr[0]

    if op == 'let':
        _, var, val = expr
        value = eval_expr(val)
        symbol_table[var] = value
        return value

    elif op == 'add':
        return eval_expr(expr[1]) + eval_expr(expr[2])

    elif op == 'sub':
        return eval_expr(expr[1]) - eval_expr(expr[2])

    elif op == 'mul':
        return eval_expr(expr[1]) * eval_expr(expr[2])

    elif op == 'div':
        denominator = eval_expr(expr[2])
        if denominator == 0:
            raise ZeroDivisionError("Division by zero")
        return eval_expr(expr[1]) // denominator

    elif op == 'if':
        _, cond, t_branch, f_branch = expr
        if eval_expr(cond) > THRESHOLD:
            return eval_expr(t_branch)
        else:
            return eval_expr(f_branch)

    elif op == 'while':
        _, cond, body = expr
        result = None
        count = 0
        while eval_expr(cond) > 0:
            result = eval_expr(body)
            count += 1
            if count > 1000:
                raise RuntimeError("Infinite loop detected")
        return result

    elif op == 'func':
        _, name, param, body = expr
        symbol_table[name] = ('func', param, body)
        return name

    elif op == 'call':
        _, name, arg = expr
        func = symbol_table.get(name)
        if func is None:
            raise NameError(f"Function {name} not defined")
        _, param, body = func
        local_backup = symbol_table.copy()
        symbol_table[param] = eval_expr(arg)
        result = eval_expr(body)
        symbol_table.clear()
        symbol_table.update(local_backup)
        return result

    else:
        raise Exception(f"Unknown operation: {op}")

# Execute full program (multiple expressions)
def execute(program):
    result = None
    for expr in program:
        result = eval_expr(expr)
    return result

# ---------------- SAMPLE PROGRAM ----------------

sample_program = """
(let x 17)
(let y 13)
(let z (add x y))
(func inc n (add n 7))
(if z (call inc z) (sub z 7))
"""

# ---------------- RUN ----------------

print("--- TOKEN STREAM ---")
tokens = tokenize(sample_program)
print(tokens)

print("\n--- PARSE TREE ---")
parsed = parse(tokens.copy())
print(parsed)

print("\n--- EXECUTION ---")
try:
    result = execute(parsed)
    print("Final Result:", result)
except Exception as e:
    print("Error:", e)

print("\n--- SYMBOL TABLE ---")
for k, v in symbol_table.items():
    print(f"Name: {k} | Value: {v} | Scope: global")

print("\n--- SIGNATURE ---")
print("CDF:1321132|REG:677351|DOMAIN:CustomLang|TAG:jogu|IMPL:Python")

# ---------------- NEGATIVE TESTS ----------------

print("\n--- NEGATIVE TESTS ---")

# 1. Syntax Error
try:
    parse(['(', 'let', 'x', '5'])
except Exception as e:
    print("Syntax Error Test:", e)

# 2. Scope Error
try:
    eval_expr(['add', 'a', 5])
except Exception as e:
    print("Scope Error Test:", e)

# 3. Runtime Error
try:
    eval_expr(['div', 5, 0])
except Exception as e:
    print("Runtime Error Test:", e)
