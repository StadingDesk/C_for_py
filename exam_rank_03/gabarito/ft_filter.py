def ft_filter(text, needle):
    if not needle:
        return text
    out = []
    i = 0
    L = len(needle)
    while i < len(text):
        if text[i:i + L] == needle:
            out.append("*" * L)
            i += L
        else:
            out.append(text[i])
            i += 1
    return "".join(out)
