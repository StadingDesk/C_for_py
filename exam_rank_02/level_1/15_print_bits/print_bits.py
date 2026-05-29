import sys


def to_bits(n):
    # TODO: retorne a string de 8 bits de n (sem bin()/format)
    pass


def main():
    if len(sys.argv) == 2:
        print(to_bits(int(sys.argv[1])))
    else:
        print()


if __name__ == "__main__":
    main()
