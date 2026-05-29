import sys


def ulstr(s):
    # TODO: troque maiúsculas<->minúsculas; resto inalterado
    pass


def main():
    if len(sys.argv) == 2:
        print(ulstr(sys.argv[1]))
    else:
        print()


if __name__ == "__main__":
    main()
