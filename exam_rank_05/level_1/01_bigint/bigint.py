class bigint:
    def __init__(self, value=0):
        # TODO: guarde o número como string de dígitos (sem zeros à esquerda)
        pass

    # TODO: __add__, __lshift__ (<<), __rshift__ (>>),
    #       __lt__, __le__, __gt__, __ge__, __eq__, __ne__, __str__/__repr__


def main():
    a = bigint(42)
    b = bigint(21)
    d = bigint(1337)
    print("a =", a)
    print("a + b =", a + b)
    print("b << 3 =", b << 3)
    print("d >> 2 =", d >> 2)
    big = bigint("99999999999999999999")
    print("big + 1 =", big + bigint(1))
    print("a < d:", a < d)
    print("a == 42:", a == bigint(42))
    print("d >= b:", d >= b)


if __name__ == "__main__":
    main()
