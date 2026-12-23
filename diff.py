import nodes
import parser
import algebra

def diff(expr: nodes.Expr, var: str) -> nodes.Expr:
    if isinstance(expr, nodes.Num):
        return nodes.Num(0)


