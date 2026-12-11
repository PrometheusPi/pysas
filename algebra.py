import nodes

def simplify(expr: nodes.Expr) -> nodes.Expr:
    # single variables or numbers can't be further simplified
    if isinstance(expr, (nodes.Var, nodes.Num)):
        return expr
