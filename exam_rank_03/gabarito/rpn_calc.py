def _trunc_div(a, b):
    q = abs(a) // abs(b)
    if (a < 0) != (b < 0):
        q = -q
    return q


def rpn_calc(s):
    stack = []
    for tok in s.split():
        if len(tok) == 1 and tok in "+-*/":
            b = stack.pop()
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                stack.append(_trunc_div(a, b))
        else:
            stack.append(int(tok))
    return stack[0]
