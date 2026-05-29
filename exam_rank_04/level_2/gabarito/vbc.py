class _V:
    def __init__(self, s):
        self.s = s
        self.i = 0

    def cur(self):
        return self.s[self.i] if self.i < len(self.s) else None

    def err(self):
        c = self.cur()
        if c is None:
            raise ValueError("Unexpected end of input")
        raise ValueError("Unexpected token '%s'" % c)

    def expr(self):
        v = self.term()
        while self.cur() == "+":
            self.i += 1
            v += self.term()
        return v

    def term(self):
        v = self.factor()
        while self.cur() == "*":
            self.i += 1
            v *= self.factor()
        return v

    def factor(self):
        c = self.cur()
        if c == "(":
            self.i += 1
            v = self.expr()
            if self.cur() != ")":
                self.err()
            self.i += 1
            return v
        if c is not None and c.isdigit():
            self.i += 1
            return int(c)
        self.err()


def vbc(s):
    p = _V(s)
    v = p.expr()
    if p.cur() is not None:
        p.err()
    return v
