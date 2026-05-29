import sys


def rstr_capitalize(s):
    # TODO: última letra de cada palavra em maiúscula, resto minúscula
    pass


def main():
    if len(sys.argv) >= 2:
        for arg in sys.argv[1:]:
            print(rstr_capitalize(arg))
    else:
        print()


if __name__ == "__main__":
    main()
