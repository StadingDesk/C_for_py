def gnl(s):
    lines = []
    cur = ""
    for c in s:
        cur += c
        if c == "\n":
            lines.append(cur)
            cur = ""
    if cur:
        lines.append(cur)
    return lines
