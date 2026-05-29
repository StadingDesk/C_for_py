import sys


def alpha_mirror(s):
    # TODO: espelhe cada letra no alfabeto (a<->z, b<->y, ...); resto inalterado
    pass


def main():
    if len(sys.argv) == 2:
        print(alpha_mirror(sys.argv[1]))
    else:
        print()


if __name__ == "__main__":
    main()
