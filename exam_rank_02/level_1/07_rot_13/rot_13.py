import sys


def rot_13(s):
    # TODO: desloque cada letra 13 posições (com wrap em z/Z); resto inalterado
    pass


def main():
    if len(sys.argv) == 2:
        print(rot_13(sys.argv[1]))
    else:
        print()


if __name__ == "__main__":
    main()
