def n_queens(n):
    sols = []
    cols = []

    def safe(c):
        r = len(cols)
        for rr, cc in enumerate(cols):
            if cc == c or abs(cc - c) == r - rr:
                return False
        return True

    def bt():
        if len(cols) == n:
            sols.append(" ".join(str(c) for c in cols))
            return
        for c in range(n):
            if safe(c):
                cols.append(c)
                bt()
                cols.pop()

    if n > 0:
        bt()
    return sols
