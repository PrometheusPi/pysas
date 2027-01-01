import nodes
import parser
import algebra

def linear_coeffs(expr: nodes.Expr, var: str) -> tuple[float, float]:
    expr = algebra.simplify(expr)
    if isinstance(expr, nodes.Num):
        return (0.0, expr.value)
    if isinstance(expr, nodes.Var):
        return (1.0, 0.0) if expr.name == var else (0.0, 0.0)
    

if __name__ == "__main__":
    test_num = parser.Parser("12").parse()
    if linear_coeffs(test_num, 'x') != (0.0, 12.0):
        raise AssertionError("linear_coeffs fails: number")
    test_var = parser.Parser("x").parse()
    if linear_coeffs(test_var, 'x') != (1.0, 0.0):
        raise AssertionError("linear_coeffs fails: var = x")
    test_var = parser.Parser("y").parse()
    if linear_coeffs(test_var, 'x') != (0.0, 0.0):
        raise AssertionError("linear_coeffs fails: var != x")
