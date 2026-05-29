import sys


def lcm(a, b):
    # TODO: retorne o MMC de a e b (0 se algum for 0)
    pass


def main():
    if len(sys.argv) == 3:
        print(lcm(int(sys.argv[1]), int(sys.argv[2])))
    else:
        print()


if __name__ == "__main__":
    main()
