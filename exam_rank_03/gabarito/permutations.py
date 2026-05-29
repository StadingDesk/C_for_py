def permutations(s):
    chars = sorted(s)
    n = len(chars)
    used = [False] * n
    cur = []
    result = []

    def bt():
        if len(cur) == n:
            result.append("".join(cur))
            return
        for i in range(n):
            if used[i]:
                continue
            if i > 0 and chars[i] == chars[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            cur.append(chars[i])
            bt()
            cur.pop()
            used[i] = False

    bt()
    return result
