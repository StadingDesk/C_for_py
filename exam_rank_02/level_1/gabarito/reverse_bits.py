def reverse_bits(n):
    r = 0
    for i in range(8):
        r = (r << 1) | ((n >> i) & 1)
    return r
