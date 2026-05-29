def snake_to_camel(s):
    out = []
    up = False
    for c in s:
        if c == "_":
            up = True
        elif up:
            out.append(c.upper())
            up = False
        else:
            out.append(c)
    return "".join(out)
