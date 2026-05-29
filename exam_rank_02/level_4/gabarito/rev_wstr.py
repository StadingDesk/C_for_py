def rev_wstr(s):
    words = s.split()
    out = ""
    i = len(words) - 1
    while i >= 0:
        out += words[i]
        if i > 0:
            out += " "
        i -= 1
    return out
