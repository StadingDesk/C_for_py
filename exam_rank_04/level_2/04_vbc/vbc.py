import sys


def vbc(s):
    # TODO: avalie a expressão (dígitos 0-9, + *, parênteses).
    #   Em erro levante ValueError("Unexpected token '<c>'") ou
    #   ValueError("Unexpected end of input").
    pass


def main():
    if len(sys.argv) != 2:
        return
    try:
        print(vbc(sys.argv[1]))
    except ValueError as e:
        print(str(e))


if __name__ == "__main__":
    main()
