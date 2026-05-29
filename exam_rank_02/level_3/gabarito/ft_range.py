def ft_range(start, end):
    if start <= end:
        return list(range(start, end + 1))
    return list(range(start, end - 1, -1))
