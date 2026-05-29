def rotone(s):
    res = ""
    for c in s:
        if "a" <= c <= "z":
            res += chr((ord(c) - ord("a") + 1) % 26 + ord("a"))
        elif "A" <= c <= "Z":
            res += chr((ord(c) - ord("A") + 1) % 26 + ord("A"))
        else:
            res += c
    return res
