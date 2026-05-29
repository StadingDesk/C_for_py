def tab_mult(n):
    lines = []
    for i in range(1, 10):
        lines.append(str(n) + " x " + str(i) + " = " + str(n * i))
    return "\n".join(lines)
