def wdmatch(s1, s2):
    j = 0
    for c in s1:
        found = False
        while j < len(s2):
            if s2[j] == c:
                found = True
                j += 1
                break
            j += 1
        if not found:
            return ""
    return s1
