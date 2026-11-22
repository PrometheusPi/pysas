from dataclasses import dataclass

# requires python 3.12+
type Expr = Num | Var | Add | Sub | Mul | Div | Pow

@dataclass(frozen=True)
class Num:
    value: float

@dataclass(frozen=True)
class Var:
    name: str

@dataclass(frozen=True)
class Add:
    left: Expr
    right: Expr

@dataclass(frozen=True)
class Sub:
    left: Expr
    right: Expr
    
@dataclass(frozen=True)
class Mul:
    left: Expr
    right: Expr

@dataclass(frozen=True)
class Div:
    left: Expr
    right: Expr

@dataclass(frozen=True)
class Pow:
    left: Expr
    right: Expr

if __name__ == "__main__":
    num1 = Num(5.0)
    num2 = Var('x')
    add = Add(num1, num2)
    print(add)
