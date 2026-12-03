
import random
import ast

# Level 1 is the highest priority.
precedence = {
    "()": 1,
    "[] (call) . (attribute)": 2,
    "**": 3,
    "unary + - ~": 4,
    "* / // %": 5,
    "+ -": 6,
    "<< >>": 7,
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
}

# AST operator mapping
op_map = {
    ast.Pow: "**",
    ast.UAdd: "+",
    ast.USub: "-",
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

# Map each operator to its precedence level
level_map = {
    "**": 3,
    "unary + - ~": 4,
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
}

# Question pool
questions = [
    "2 + 3 * 4 ** 2",
    "2 ** 3 ** 2",
    "-3 ** 2",
    "~5 + 2",
    "17 // 5 + 17 % 5",
    "2 + 3 << 1",
    "6 & 3 ^ 2 | 1",
    "3 < 4 == 4",
    "not 3 < 5",
    "True or False and False",
    "1 if 2 < 3 else 4",
    "(lambda x: x + 2)(3) * 4",
    "[10, 20, 30][1] + 2",
    "(3).real + 1",
    "(x := 5) + 2",
    "1 is not 2",
    "2 in [1, 2, 3]",
    "not (2 in [1, 2]) or False",
    "1 + 2 * 3 == 7 and 4 > 2",
    "(lambda x: x ** 2)(3) + 5",
    "(x := 10) if True else 0",
    "5 & 3 | 2 ^ 1",
    "20 - 4 * 2 // 3",
]


def get_operators(expression):
    tree = ast.parse(expression, mode="eval")
    found = set()

    for node in ast.walk(tree):

        if isinstance(node, ast.BinOp):
            op = op_map.get(type(node.op))
            if op:
                found.add(op)

        elif isinstance(node, ast.UnaryOp):
            op = op_map.get(type(node.op))
            if op:
                found.add(op)

        elif isinstance(node, ast.BoolOp):
            op = op_map.get(type(node.op))
            if op:
                found.add(op)

        elif isinstance(node, ast.Compare):
            for op in node.ops:
                found.add(op_map[type(op)])

        elif isinstance(node, ast.IfExp):
            found.add("if else")

        elif isinstance(node, ast.Lambda):
            found.add("lambda")

        elif isinstance(node, ast.NamedExpr):
            found.add(":=")

        elif isinstance(node, ast.Subscript):
            found.add("[] (call) . (attribute)")

        elif isinstance(node, ast.Call):
            found.add("[] (call) . (attribute)")

        elif isinstance(node, ast.Attribute):
            found.add("[] (call) . (attribute)")

    # Group operators by precedence level
    result = {}

    for op in found:
        level = level_map.get(op, 11)
        result.setdefault(level, []).append(op)

    return result


def show_precedence(expression):
    result = get_operators(expression)

    print("\nOperators used (highest priority first):")

    for level in sorted(result):
        print(
            f"Level {level:2}: "
            + ", ".join(sorted(result[level]))
        )


def quiz():
    print("=== Python Operator Precedence Quiz ===")
    print("Type 'stop' to exit.")

    while True:
        expression = random.choice(questions)

        print("\n" + "=" * 40)
        print("Question:")
        print(expression)

        answer = input("Your answer: ").strip()

        if answer.lower() == "stop":
            print("Quiz ended!")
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

            if user_answer == real_answer:
                print("Correct!")
            else:
                print("Wrong!")

            print("Real answer:", real_answer)

            show_precedence(expression)

        except Exception as e:
            print("Evaluation error:", e)


quiz()
