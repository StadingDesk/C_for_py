def camel_to_snake(s):
    out = []
    for c in s:
        if c.isupper():
            out.append("_" + c.lower())
        else:
            out.append(c)
    return "".join(out)
