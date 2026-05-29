def _valid(s):
    bal = 0
    for c in s:
        if c == "(":
            bal += 1
        elif c == ")":
            bal -= 1
            if bal < 0:
                return False
    return bal == 0


def rip(s):
    level = {s}
    seen = {s}
    while level:
        valids = sorted(x for x in level if _valid(x))
        if valids:
            return valids
        nxt = set()
        for cur in level:
            for i in range(len(cur)):
                if cur[i] in "()":
                    t = cur[:i] + cur[i + 1:]
                    if t not in seen:
                        seen.add(t)
                        nxt.add(t)
        level = nxt
    return [""]
