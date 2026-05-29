def flood_fill(grid, begin):
    if not grid:
        return []
    cells = [list(row) for row in grid]
    x0, y0 = begin
    h = len(cells)
    w = len(cells[0])
    target = cells[y0][x0]
    stack = [(x0, y0)]
    while stack:
        x, y = stack.pop()
        if x < 0 or y < 0 or x >= w or y >= h:
            continue
        if cells[y][x] != target:
            continue
        cells[y][x] = "F"
        stack.append((x + 1, y))
        stack.append((x - 1, y))
        stack.append((x, y + 1))
        stack.append((x, y - 1))
    return ["".join(row) for row in cells]
