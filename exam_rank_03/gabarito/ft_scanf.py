def ft_scanf(s, fmt):
    res = []
    i = 0
    k = 0
    n = len(s)
    m = len(fmt)

    def skip_ws(idx):
        while idx < n and s[idx] in " \t\n":
            idx += 1
        return idx

    while k < m:
        c = fmt[k]
        if c == "%" and k + 1 < m:
            spec = fmt[k + 1]
            k += 2
            if spec == "d":
                i = skip_ws(i)
                start = i
                if i < n and s[i] in "+-":
                    i += 1
                digs = i
                while i < n and s[i].isdigit():
                    i += 1
                if i == digs:
                    break
                res.append(int(s[start:i]))
            elif spec == "s":
                i = skip_ws(i)
                start = i
                while i < n and s[i] not in " \t\n":
                    i += 1
                if i == start:
                    break
                res.append(s[start:i])
            elif spec == "c":
                if i >= n:
                    break
                res.append(s[i])
                i += 1
            else:
                break
        elif c in " \t\n":
            i = skip_ws(i)
            k += 1
        else:
            if i < n and s[i] == c:
                i += 1
                k += 1
            else:
                break
    return res
