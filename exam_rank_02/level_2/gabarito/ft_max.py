def ft_max(tab):
    if not tab:
        return 0
    m = tab[0]
    for x in tab:
        if x > m:
            m = x
    return m
