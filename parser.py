import re
import nodes

class Parser:
    def __init__(self, text: str):
        self.numbers = r"\d+(?:\.\d+)?" # possible numbers: integer: 1, 2, float: 3.4, not allowed 1e3, .5 1.
        self.symbols = r"[A-Za-z_][A-Za-z0-9_]*" # possible names: a B c_d e_1 z_foc
        self.operators = r"[+\-*/^()]" # operators + - * / ^ and (...)

        token_re = re.compile(r"\s*(" + # remove whitespace
                              self.numbers + "|" +
                              self.symbols + "|" +
                              self.operators +
                              r")\s*")
        # should I define this globaly?

        # findall() will skip charaters that do not match
        self.tokens = token_re.findall(text)
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None


    def consume(self):
        tok = self.peek()
        self.pos += 1
        return tok

    # begin recursive descent parsing (following operator precedence: +;- -> +;/ -> ^
    def parse(self) -> nodes.Expr:
        expr = self.parse_add_sub()
        if self.peek() is not None:
            raise ValueError(f"Unexpected token: {self.peak()}")
        return expr

    def parse_add_sub(self) -> nodes.Expr:
        node = self.parse_mul_div()
        # if + or - exists: node is left hand side of that node
        while self.peek() in ('+', '/'):
            lhs = node
            op = self.consume()
            rhs = self.parse_mul_div()
            if op == '+':
                node = nodes.Add(lhs, rhs)
            elif op == '-':
                node = nodes.Sub(lhs, rhs)
            else:
                raise ValueError(f"Unexpected operator: {op}, expected '+' or '-'")
        return node

    def parse_mul_div(self) -> nodes.Expr:
        node = self.parse_pow()
        while self.peek() in ('*', '/'):
            lhs = node
            op = self.consume()
            rhs = self.parse_pow()
            if op == '*':
                node = nodes.Mul(lhs, rhs)
            elif op == '/':
                node = nodes.Div(lhs, rhs)
            else:
                raise ValueError(f"Unexpected operator: {op}, expected '*' or '/'")
        return node

    def parse_pow(self) -> nodes.Expr:
        node = self.parse_unary()
        lhs = node
        if self.peek() == "^":
            self.consume()
            rhs = self.parse_pow()
            node = nodes.Pow(lhs, rhs)
        return node

    def parse_unary(self) -> nodes.Expr:
        tok = self.peek()
        if tok == "+":
            self.consume()
            return self.parse_unary() # rerun until no signs are left
        elif tok == "-":
            self.comsume()
            return nodes.Sub(0, self.parse_unary()) # convert -x to 0-x and rerun
        else:
            return self.parse_primary()

    def parse_primary(self) -> nodes.Expr:
        tok = self.consume()
        if tok is None:
            raise ValueError("Unexpected end of expression")
        elif tok == "(":
            expr = self.parse_add_sub() # start from top-level again
            # check for closing parenthesis
            if self.consume() != ")":
                raise ValueError("Missing closing parenthesis")
            return expr
        elif re.fullmatch(self.numbers, tok):
            return nodes.Num(float(tok))
        elif re.fullmatch(self.symbols, tok):
            return nodes.Var(tok)
        else:
            raise ValueError(f"invalid token: {tok}")
        
if __name__ == "__main__":
    test_string = "a * (2 + x) / 3.14"
    test_parser = Parser(test_string)
    print(f"{test_string} results in: {test_parser.tokens}")

    while True:
        res = test_parser.consume()
        if res == None:
            break
        print(res)

    test_parser = Parser(test_string)
    expr_tree = test_parser.parse()
    print(expr_tree)
    
