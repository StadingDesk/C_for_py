def _trunc_div(a, b):
    q = abs(a) // abs(b)
    if (a < 0) != (b < 0):
        q = -q
    return q


def _trunc_mod(a, b):
    r = abs(a) % abs(b)
    if a < 0:
        r = -r
    return r


def do_op(a, op, b):
    if op == "+":
        return str(a + b)
    if op == "-":
        return str(a - b)
    if op == "*":
        return str(a * b)
    if op == "/":
        if b == 0:
            return "stop : division by zero"
        return str(_trunc_div(a, b))
    if op == "%":
        if b == 0:
            return "stop : modulo by zero"
        return str(_trunc_mod(a, b))
    return "0"
