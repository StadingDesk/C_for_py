class vect2:
    def __init__(self, x=0, y=0):
        # TODO: guarde as componentes
        pass

    # TODO: implemente __getitem__, __setitem__, __add__, __sub__, __mul__,
    #       __rmul__, __neg__, __eq__, __ne__ e __repr__ (formato "{x, y}")


def main():
    v1 = vect2()
    v2 = vect2(1, 2)
    v3 = vect2(2, 3)
    print("v1:", v1)
    print("v2:", v2)
    print("v2 + v3:", v2 + v3)
    print("v3 - v2:", v3 - v2)
    print("v2 * 3:", v2 * 3)
    print("3 * v2:", 3 * v2)
    print("-v3:", -v3)
    print("v2[0], v2[1]:", v2[0], v2[1])
    v2[0] = 9
    print("apos v2[0]=9:", v2)
    print("v2 == v3:", v2 == v3)
    print("v2 != v3:", v2 != v3)


if __name__ == "__main__":
    main()
