"""A simple command-line calculator.

Run it with no arguments for an interactive prompt, or pass an
expression directly:  python calculator.py "2 + 3 * 4"
"""

import ast
import operator
import sys

# Only these operations are allowed, so arbitrary code can't be evaluated.
BINARY_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def evaluate(expression: str) -> float:
    """Safely evaluate an arithmetic expression string."""
    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise ValueError(f"Invalid expression: {expression!r}") from exc
    return _eval_node(tree.body)


def _eval_node(node: ast.AST) -> float:
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in BINARY_OPS:
        return BINARY_OPS[type(node.op)](_eval_node(node.left), _eval_node(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY_OPS:
        return UNARY_OPS[type(node.op)](_eval_node(node.operand))
    raise ValueError(f"Unsupported operation: {ast.dump(node)}")


def format_result(value: float) -> str:
    """Show whole numbers without a trailing .0"""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def repl() -> None:
    print("Python Calculator")
    print("Supported: + - * / // % ** and parentheses")
    print("Type 'quit' or press Ctrl+C to exit.\n")
    while True:
        try:
            line = input("calc> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        if line.lower() in ("quit", "exit", "q"):
            break
        try:
            print(format_result(evaluate(line)))
        except ZeroDivisionError:
            print("Error: division by zero")
        except ValueError as exc:
            print(f"Error: {exc}")


def main() -> None:
    if len(sys.argv) > 1:
        expression = " ".join(sys.argv[1:])
        try:
            print(format_result(evaluate(expression)))
        except ZeroDivisionError:
            sys.exit("Error: division by zero")
        except ValueError as exc:
            sys.exit(f"Error: {exc}")
    else:
        repl()


if __name__ == "__main__":
    main()
