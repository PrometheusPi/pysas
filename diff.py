import nodes
import parser
import algebra

def diff(expr: nodes.Expr, var: str) -> nodes.Expr:
    if isinstance(var, str):
        var = nodes.Var(var)
    elif isinstance(var, nodes.Var):
        pass
    else:
        raise TypeError("var needs to be a str or a nodes.Var")
    
    if isinstance(expr, nodes.Num):
        return nodes.Num(0)
    if isinstance(expr, nodes.Var):
        if expr == var:
            return nodes.Num(1)
        else:
            return nodes.Num(0)
    if isinstance(expr, nodes.Add):
        return algebra.simplify(nodes.Add(
            diff(expr.left, var), diff(expr.right, var)))
    if isinstance(expr, nodes.Sub):
        return algebra.simplify(nodes.Sub(
            diff(expr.left, var), diff(expr.right, var)))
    if isinstance(expr, nodes.Mul):
        return algebra.simplify(nodes.Add(
            nodes.Mul(diff(expr.left, var), expr.right),
            nodes.Mul(expr.left, diff(expr.right, var))
            ))
    if isinstance(expr, nodes.Div):
        num = nodes.Sub(
            nodes.Mul(diff(expr.left, var), expr.right),
            nodes.Mul(expr.left, diff(expr.right, var))
        )
        return algebra.simplify(nodes.Div(num, nodes.Pow(expr.right, nodes.Num(2))))
    if isinstance(expr, nodes.Pow):
        if isinstance(expr.exp, nodes.Num):
            c = expr.exp.value
            return algebra.simplify(
                nodes.Mul(
                    nodes.Mul(nodes.Num(c),
                              nodes.Pow(expr.base, nodes.Num(c-1))),
                    diff(expr.base, var))
            )
        raise NotImplementedError("non-number exponent not supported by diff")
    return nodes.Num(0)
    
if __name__ == '__main__':
    test_num = parser.Parser('12').parse()
    if diff(test_num, 'x') != nodes.Num(0):
        raise AssertionError("d/dx 12 = 0 not fulfilled")
    test_varx = parser.Parser("x").parse()
    if diff(test_varx, 'x') != nodes.Num(1):
        raise AssertionError("d/dx x = 1 not fulfilled")
    test_vara = parser.Parser("a").parse()
    if diff(test_vara, 'x') != nodes.Num(0):
        raise AssertionError("d/dx a = 0 not fulfilled")
    test_sum = parser.Parser("x + a").parse()
    if diff(test_sum, nodes.Var('x')) != nodes.Num(1):
        raise AssertionError("d/dx (x +a) = 1 not fulfilled")
    test_mul = parser.Parser("12*x").parse()
    if diff(test_mul, 'x') != nodes.Num(12):
        raise AssertionError("d/dx 12*x = 12 not fulfilled")
    test_div = parser.Parser("x/x").parse()
    if diff(test_div, 'x') != nodes.Num(0):
        raise AssertionError("d/dx x/x = 0 not fulfilled")
    test_poly = parser.Parser("x^12").parse()
    solution_poly = parser.Parser("12 * x^11").parse()
    if diff(test_poly, 'x') != solution_poly:
        raise AssertionError("d/dx x^12 = 12 x^11 not fulfilled")
    test_poly = parser.Parser("(x^3-2*x^2+x+3)/(x^2+1)").parse()
    solution_poly = parser.Parser("((3*x^2-2*2*x^1+1)*(x^2+1) - (x^3-2*x^2+x+3)*(2*x^1))/((x^2+1)^2)").parse()
    print(diff(test_poly, 'x'))
    print(solution_poly)
    if diff(test_poly, 'x') != solution_poly:
        raise AssertionError("complex test failed")
