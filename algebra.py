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
        if isinstance(lhs, nodes.Num) and lhs.value == 0:
            return rhs
        if isinstance(rhs, nodes.Num) and rhs.value == 0:
            return lhs
        if lhs == rhs:
            return simplify(nodes.Mul(nodes.Num(2), lhs))
        return nodes.Add(lhs, rhs)

    if isinstance(expr, nodes.Sub):
        lhs, rhs = simplify(expr.left), simplify(expr.right)
        if isinstance(lhs, nodes.Num) and isinstance(rhs, nodes.Num):
            return nodes.Num(lhs - rhs)
        if isinstance(rhs, nodes.Num) and rhs.value == 0:
            return lhs
        if lhs == rhs:
            return nodes.Num(0)
        return nodes.Sub(lhs, rhs)

    if isinstance(expr, nodes.Mul):
        lhs, rhs = simplify(expr.left), simplify(expr.right)
        if isinstance(lhs, nodes.Num) and isinstance(rhs, nodes.Num):
            return nodes.Num(lhs.value * rhs.value)
        if (isinstance(lhs, nodes.Num) and lhs.value == 0) or (isinstance(rhs, nodes.Num) and rhs.value == 0):
            return nodes.Num(0)
        if isinstance(lhs, nodes.Num) and lhs.value == 1:
            return rhs
        if isinstance(rhs, nodes.Num) and rhs.value == 1:
            return lhs
        if lhs == rhs:
            return simplify(nodes.Pow(lhs, nodes.Num(2)))
        return expr

    if isinstance(expr, nodes.Div):
        lhs, rhs = simplify(expr.left), simplify(expr.right)
        if isinstance(rhs, nodes.Num) and rhs.value == 0:
            raise ZeroDivisionError("Division by zero")
        if isinstance(rhs, nodes.Num) and rhs.value == 1:
            return lhs
        if isinstance(lhs, nodes.Num) and lhs.value == 0:
            return nodes.Num(0)
        if lhs == rhs:
            return nodes.Num(1)
        return nodes.Div(lhs, rhs)
    
    if isinstance(expr, nodes.Pow):
        base, exponent = simplify(expr.base), simplify(expr.exp)
        if isinstance(exponent, nodes.Num) and exponent.value == 0:
            return nodes.Num(1)
        if isinstance(exponent, nodes.Num) and exponent.value == 1:
            return base
        if isinstance(base, nodes.Num) and isinstance(exponent, nodes.Num):
            return nodes.Num(base.value ** exponent.value)
        return nodes.Pow(base, exponent)
    
if __name__ == "__main__":
    test_1num = parser.Parser("42").parse()
    if simplify(test_1num) != nodes.Num(42):
        raise AssertionError("Numbers to not get returned")
    test_2nums = parser.Parser("12 + 8").parse()
    if simplify(test_2nums) != nodes.Num(20):
        raise AssertionError("Adding two numbers fails")
    test_zero = parser.Parser("a + 0.0").parse()
    if simplify(test_zero) != nodes.Var("a"):
        raise AssertionError("Adding zero to variable does not simplify")
    test_double = parser.Parser("a + a").parse()
    if simplify(test_double) != nodes.Mul(nodes.Num(2), nodes.Var("a")):
        raise AssertionError("a+a=2a does not simplify")
    test_doubleSub = parser.Parser("a - a").parse()
    if simplify(test_doubleSub) != nodes.Num(0):
        raise AssertionError("a-a=0 does not simplify")
    test_zeroMul = parser.Parser("a * 0").parse()
    if simplify(test_zeroMul) != nodes.Num(0):
        raise AssertionError("a*0=0 does not simplify")
    test_oneMul = parser.Parser("a * 1").parse()
    if simplify(test_oneMul) != nodes.Var('a'):
        raise AssertionError("a*1=a does not simplify")
    test_doubleMul = parser.Parser("a * a").parse()
    if simplify(test_doubleMul) != nodes.Pow(nodes.Var('a'), nodes.Num(2)):
        raise AssertionError("a*a=a^2 does not simplify")
    test_divByZero = parser.Parser("a / 0").parse()
    try:
        simplify(test_divByZero)
    except ZeroDivisionError:
        pass
    else:
        raise AssertionError("a/0 did not trigger an error")
    test_divByOne = parser.Parser("a / 1").parse()
    if simplify(test_divByOne) != nodes.Var('a'):
        raise AssertionError("a/1=a does not simplify")
    test_divZero = parser.Parser("0 / a").parse()
    if simplify(test_divZero) != nodes.Num(0):
        raise AssertionError("0/a=0 does not simplify")
    test_divSame = parser.Parser("a / a").parse()
    if simplify(test_divSame) != nodes.Num(1):
        raise AssertionError("a/a=1 does not simplify")
    test_powZero = parser.Parser("a^0").parse()
    if simplify(test_powZero) != nodes.Num(1):
        raise AssertionError("a^0=0 does not simplify")
    test_powOne = parser.Parser("a^1").parse()
    if simplify(test_powOne) != nodes.Var('a'):
        raise AssertionError("a^1=a does not simplify")
    test_powNum = parser.Parser("(1+2)^4").parse()
    if simplify(test_powNum) != nodes.Num(81):
        raise AssertionError("(1+2)^3=81 does not simplify")
    
