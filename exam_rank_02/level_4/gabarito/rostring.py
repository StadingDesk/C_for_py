def rostring(s):
    words = s.split()
    if not words:
        return ""
    return " ".join(words[1:] + words[:1])
