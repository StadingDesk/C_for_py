import sys


def putstr(s):
    # TODO: retorne a string a ser impressa (será impressa SEM \n no final)
    pass


def main():
    if len(sys.argv) == 2:
        print(putstr(sys.argv[1]), end="")


if __name__ == "__main__":
    main()
