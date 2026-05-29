def _step(board, width, height):
    new = [[False] * width for _ in range(height)]
    for i in range(height):
        for j in range(width):
            cnt = 0
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    if di == 0 and dj == 0:
                        continue
                    ni, nj = i + di, j + dj
                    if 0 <= ni < height and 0 <= nj < width and board[ni][nj]:
                        cnt += 1
            if board[i][j]:
                new[i][j] = cnt in (2, 3)
            else:
                new[i][j] = cnt == 3
    return new


def life(width, height, iterations, commands):
    board = [[False] * width for _ in range(height)]
    x = y = 0
    drawing = False

    def draw():
        if 0 <= y < height and 0 <= x < width:
            board[y][x] = True

    for c in commands:
        if c == "x":
            drawing = not drawing
            if drawing:
                draw()
            continue
        if c == "w":
            y -= 1
        elif c == "s":
            y += 1
        elif c == "a":
            x -= 1
        elif c == "d":
            x += 1
        if drawing:
            draw()

    for _ in range(iterations):
        board = _step(board, width, height)

    return "\n".join("".join("O" if cell else " " for cell in row) for row in board)
