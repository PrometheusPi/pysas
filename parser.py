import re

class Parser:
    def __init__(self, text: str):
        numbers = "\d+(?:\.\d+)?" # possible numbers: integer: 1, 2, float: 3.4, not allowed 1e3, .5 1.
        symbols = "[A-Za-z_][A-Za-z0-9]*" # possible names: a B c_d e_1 z_foc
        operators = "[+\-*/^()]" # operators + - * / ^ and (...)

        token_re = re.compile("\s*(" + # remove whitespace
                              numbers + "|" +
                              symbols + "|" +
                              operators +
                              ")\s*")
        # should I define this globaly?

        # findall() will skip charaters that do not match
        self.tokens = token_re.findall(text)
        self.pos = 0



if __name__ == "__main__":
    test_string = "a * (2 + x) / 3.14"
    print(f"{test_string} results in: {Parser(test_string).tokens}")
