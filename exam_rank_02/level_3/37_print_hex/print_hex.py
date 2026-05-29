import sys


def to_hex(n):
    # TODO: retorne a STRING hexadecimal (minúscula) de n, sem hex()/format
    pass


def main():
    if len(sys.argv) == 2:
        print(to_hex(int(sys.argv[1])))
    else:
        print()


if __name__ == "__main__":
    main()
