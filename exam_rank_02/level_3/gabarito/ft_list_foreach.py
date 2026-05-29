def ft_list_foreach(lst, f):
    out = []
    for x in lst:
        out.append(f(x))
    return out
