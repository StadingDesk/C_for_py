def to_bits(n):
    return "".join("1" if (n >> i) & 1 else "0" for i in range(7, -1, -1))
