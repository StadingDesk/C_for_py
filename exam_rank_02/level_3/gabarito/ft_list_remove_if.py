def ft_list_remove_if(lst, ref, cmp):
    out = []
    for x in lst:
        if cmp(x, ref) != 0:
            out.append(x)
    return out
