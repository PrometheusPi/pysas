import re
import nodes

class Parser:
    def __init__(self, text: str):
        numbers = r"\d+(?:\.\d+)?" # possible numbers: integer: 1, 2, float: 3.4, not allowed 1e3, .5 1.
        symbols = r"[A-Za-z_][A-Za-z0-9]*" # possible names: a B c_d e_1 z_foc
        operators = r"[+\-*/^()]" # operators + - * / ^ and (...)

        token_re = re.compile(r"\s*(" + # remove whitespace
                              numbers + "|" +
                              symbols + "|" +
                              operators +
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

    def parse(self) -> nodes.Expr:
        pass


if __name__ == "__main__":
    test_string = "a * (2 + x) / 3.14"
    test_parser = Parser(test_string)
    print(f"{test_string} results in: {test_parser.tokens}")

    
    while True:
        res = test_parser.consume()
        if res == None:
            break
        print(res)
