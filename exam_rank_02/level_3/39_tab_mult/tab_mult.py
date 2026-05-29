import sys


def tab_mult(n):
    # TODO: retorne a STRING da tabuada de n (linhas "n x i = n*i", de 1 a 9)
    pass


def main():
    if len(sys.argv) == 2:
        print(tab_mult(int(sys.argv[1])))
    else:
        print()


if __name__ == "__main__":
    main()
