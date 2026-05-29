def rstr_capitalize(s):
    out = list(s.lower())
    n = len(out)
    i = 0
    while i < n:
        if out[i].isalnum():
            j = i
            while j < n and out[j].isalnum():
                j += 1
            out[j - 1] = out[j - 1].upper()
            i = j
        else:
            i += 1
    return "".join(out)
