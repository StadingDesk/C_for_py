def alpha_mirror(s):
    out = []
    for c in s:
        if "a" <= c <= "z":
            out.append(chr(ord("a") + ord("z") - ord(c)))
        elif "A" <= c <= "Z":
            out.append(chr(ord("A") + ord("Z") - ord(c)))
        else:
            out.append(c)
    return "".join(out)
