def ft_rrange(start, end):
    if start <= end:
        return list(range(end, start - 1, -1))
    return list(range(end, start + 1))
