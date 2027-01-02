import nodes
import parser
import algebra

def linear_coeffs(expr: nodes.Expr, var: str) -> tuple[float, float]:
    expr = algebra.simplify(expr)
    if isinstance(expr, nodes.Num):
        return (0.0, expr.value)
    if isinstance(expr, nodes.Var):
        return (1.0, 0.0) if expr.name == var else (0.0, 0.0)
    if isinstance(expr, nodes.Add):
        a1, b1 = linear_coeffs(expr.left, var)
        a2, b2 = linear_coeffs(expr.right, var)
        return (a1+a2, b1+b2)
    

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
    test_add = parser.Parser("x+2").parse()
    if linear_coeffs(test_add, 'x') != (1.0, 2.0):
        raise AssertionError("linear_coeffs fails: x+2")
    
