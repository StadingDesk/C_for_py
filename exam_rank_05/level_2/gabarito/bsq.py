def _parse_map(text):
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    if not lines:
        return None
    parts = lines[0].split(" ")
    if len(parts) != 4:
        return None
    try:
        n = int(parts[0])
    except ValueError:
        return None
    empty, obstacle, full = parts[1], parts[2], parts[3]
    if len(empty) != 1 or len(obstacle) != 1 or len(full) != 1:
        return None
    if len({empty, obstacle, full}) != 3:
        return None
    rows = lines[1:]
    if len(rows) != n or n < 1:
        return None
    width = len(rows[0])
    if width < 1:
        return None
    for r in rows:
        if len(r) != width:
            return None
        for ch in r:
            if ch not in (empty, obstacle):
                return None
    return n, empty, obstacle, full, rows, width


def bsq(text):
    parsed = _parse_map(text)
    if parsed is None:
        return "map error"
    n, empty, obstacle, full, rows, width = parsed
    dp = [[0] * width for _ in range(n)]
    best = 0
    bi = bj = 0
    for i in range(n):
        for j in range(width):
            if rows[i][j] == obstacle:
                dp[i][j] = 0
            elif i == 0 or j == 0:
                dp[i][j] = 1
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
            if dp[i][j] > best:
                best = dp[i][j]
                bi, bj = i, j
    grid = [list(r) for r in rows]
    for i in range(bi - best + 1, bi + 1):
        for j in range(bj - best + 1, bj + 1):
            grid[i][j] = full
    return "\n".join("".join(r) for r in grid)
