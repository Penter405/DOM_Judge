
import random
import ast

# ==========================================
# 1. Operator precedence
# ==========================================

precedence = {
    1: "()",
    2: "x[i], x(), x.attr",
    3: "**",
    4: "unary + - ~",
    5: "* / // %",
    6: "+ -",
    7: "<< >>",
    8: "&",
    9: "^",
    10: "|",
    11: "comparison",
    12: "not",
    13: "and",
    14: "or",
    15: "if else",
    16: "lambda",
    17: ":=",
}

# ==========================================
# 2. AST operator mapping
# ==========================================

op_map = {
    ast.Pow: "**",
    ast.UAdd: "+ (unary)",
    ast.USub: "- (unary)",
    ast.Invert: "~",
    ast.Mult: "*",
    ast.Div: "/",
    ast.FloorDiv: "//",
    ast.Mod: "%",
    ast.Add: "+",
    ast.Sub: "-",
    ast.LShift: "<<",
    ast.RShift: ">>",
    ast.BitAnd: "&",
    ast.BitXor: "^",
    ast.BitOr: "|",
    ast.Eq: "==",
    ast.NotEq: "!=",
    ast.Lt: "<",
    ast.Gt: ">",
    ast.LtE: "<=",
    ast.GtE: ">=",
    ast.Is: "is",
    ast.IsNot: "is not",
    ast.In: "in",
    ast.NotIn: "not in",
    ast.Not: "not",
    ast.And: "and",
    ast.Or: "or",
}

level_map = {
    "**": 3,
    "+ (unary)": 4,
    "- (unary)": 4,
    "~": 4,
    "*": 5, "/": 5, "//": 5, "%": 5,
    "+": 6, "-": 6,
    "<<": 7, ">>": 7,
    "&": 8,
    "^": 9,
    "|": 10,
    "comparison": 11,
    "not": 12,
    "and": 13,
    "or": 14,
    "if else": 15,
    "lambda": 16,
    ":=": 17,
    "index []": 2,
    "function call ()": 2,
    "attribute .": 2,
}

# ==========================================
# 3. Random expression generator
# ==========================================

def number():
    return str(random.randint(1, 9))


def atom():
    """Generate an integer-valued expression."""

    choices = [
        lambda: number(),

        lambda: f"[{number()}, {number()}, {number()}][{random.randint(0, 2)}]",

        lambda: f"({random.randint(1, 9)}).real",

        lambda: f"(lambda x: x + {number()})({number()})",

        lambda: f"(x := {number()})",

        lambda: f"({number()} + {number()})",
    ]

    return random.choice(choices)()


def int_expr(depth=2):
    """Generate arithmetic and bitwise expressions."""

    if depth <= 0:
        return atom()

    choice = random.randint(1, 3)

    if choice == 1:
        op = random.choice(["+", "-", "~"])
        return f"{op}{int_expr(depth - 1)}"

    elif choice == 2:
        # Exponent and shift use small right operands.
        op = random.choice(["**", "<<", ">>"])

        if op == "**":
            right = str(random.randint(0, 3))
        else:
            right = str(random.randint(0, 3))

        return f"{int_expr(depth - 1)} {op} {right}"

    else:
        op = random.choice([
            "+", "-", "*", "//", "%",
            "&", "^", "|"
        ])

        # Keep divisors positive.
        if op in ("//", "%"):
            right = str(random.randint(1, 9))
        else:
            right = int_expr(depth - 1)

        return f"{int_expr(depth - 1)} {op} {right}"


def comparison_expr():
    """Generate comparison expressions."""

    choice = random.randint(1, 5)

    if choice == 1:
        a, b, c = [random.randint(1, 9) for _ in range(3)]
        return f"{a} < {b} < {c}"

    elif choice == 2:
        op = random.choice(["<", ">", "<=", ">=", "==", "!="])
        return f"{int_expr(1)} {op} {int_expr(1)}"

    elif choice == 3:
        a = random.randint(1, 9)
        return f"{a} in [{number()}, {a}, {number()}]"

    elif choice == 4:
        return "None is None"

    else:
        return "1 is not 2"


def generate_question():
    """Generate one random expression."""

    choice = random.randint(1, 8)

    if choice == 1:
        return int_expr(2)

    elif choice == 2:
        return f"{int_expr(1)} / {random.randint(1, 9)}"

    elif choice == 3:
        return comparison_expr()

    elif choice == 4:
        return f"not ({comparison_expr()})"

    elif choice == 5:
        op = random.choice(["and", "or"])
        return f"({comparison_expr()}) {op} ({comparison_expr()})"

    elif choice == 6:
        return (
            f"{int_expr(1)} if "
            f"({comparison_expr()}) else "
            f"{int_expr(1)}"
        )

    elif choice == 7:
        return f"(lambda x: x ** {random.randint(1, 3)})({random.randint(1, 5)})"

    else:
        return f"(x := {number()}) + {int_expr(1)}"


# ==========================================
# 4. Find operators using AST
# ==========================================

def get_operators(expression):

    tree = ast.parse(expression, mode="eval")
    found = set()

    for node in ast.walk(tree):

        if isinstance(node, (ast.BinOp, ast.UnaryOp)):
            op = op_map.get(type(node.op))

            if op:
                found.add(op)

        elif isinstance(node, ast.BoolOp):
            found.add(op_map[type(node.op)])

        elif isinstance(node, ast.Compare):
            found.add("comparison")

        elif isinstance(node, ast.IfExp):
            found.add("if else")

        elif isinstance(node, ast.Lambda):
            found.add("lambda")

        elif isinstance(node, ast.NamedExpr):
            found.add(":=")

        elif isinstance(node, ast.Subscript):
            found.add("index []")

        elif isinstance(node, ast.Call):
            found.add("function call ()")

        elif isinstance(node, ast.Attribute):
            found.add("attribute .")

    return found


# ==========================================
# 5. Display precedence
# ==========================================

def show_precedence(expression):

    found = get_operators(expression)

    print("\nOperators used:")

    for level in range(1, 18):

        if level == 1:
            continue

        current = []

        for op in found:
            if level_map.get(op) == level:
                current.append(op)

        if current:
            print(
                f"Level {level:2}: "
                + ", ".join(sorted(current))
            )

    if "(" in expression:
        print("Parentheses: used for explicit grouping/calls.")

    print("\nSmaller level number = higher priority.")


# ==========================================
# 6. Quiz
# ==========================================

def quiz():

    print("=== Python Operator Precedence Quiz ===")
    print("Random expression generator")
    print("Type 'stop' to exit.\n")

    used = set()
    score = 0
    total = 0

    while True:

        # Generate a new expression.
        for _ in range(1000):
            expression = generate_question()

            if expression not in used:
                used.add(expression)
                break

        print("\n" + "=" * 45)
        print(f"Question {total + 1}")
        print(expression)

        answer = input("Your answer: ").strip()

        if answer.lower() == "stop":
            break

        try:
            real_answer = eval(
                expression,
                {"__builtins__": {}},
                {}
            )

            try:
                user_answer = ast.literal_eval(answer)
            except (ValueError, SyntaxError):
                user_answer = answer

            total += 1

            if type(user_answer) == type(real_answer) and user_answer == real_answer:
                print("\nCorrect!")
                score += 1
            else:
                print("\nWrong!")

            print("Your answer:", user_answer)
            print("Real answer:", real_answer)

            show_precedence(expression)

            print(f"\nScore: {score}/{total}")

        except Exception as e:
            print("Error:", e)

    print("\nQuiz ended!")
    print(f"Final score: {score}/{total}")


quiz()