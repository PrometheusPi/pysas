import nodes
import parser

def simplify(expr: nodes.Expr) -> nodes.Expr:
    # single variables or numbers can't be further simplified
    if isinstance(expr, (nodes.Var, nodes.Num)):
        return expr

    if isinstance(expr, nodes.Add):
        lhs, rhs = simplify(expr.left), simplify(expr.right)
        if isinstance(lhs, nodes.Num) and isinstance(rhs, nodes.Num):
            return nodes.Num(lhs.value + rhs.value)

if __name__ == "__main__":
    test_1num = parser.Parser("42").parse()
    if simplify(test_1num) != nodes.Num(42):
        raise AssertionError("Numbers to not get returned")
    test_2nums = parser.Parser("12 + 8").parse()
    if simplify(test_2nums) != nodes.Num(20):
        raise AssertionError("Adding two numbers fails")
