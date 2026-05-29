def swap_bits(n):
    return ((n >> 4) | (n << 4)) & 0xFF
