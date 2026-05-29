def sort_list(lst, cmp):
    a = list(lst)
    n = len(a)
    for i in range(n):
        for j in range(n - 1 - i):
            if not cmp(a[j], a[j + 1]):
                a[j], a[j + 1] = a[j + 1], a[j]
    return a
