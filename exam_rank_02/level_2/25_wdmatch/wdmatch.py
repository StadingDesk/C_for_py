import sys


def wdmatch(s1, s2):
    # TODO: retorne s1 se ela for "escrevível" com os chars de s2 na ordem; senão ""
    pass


def main():
    if len(sys.argv) == 3:
        print(wdmatch(sys.argv[1], sys.argv[2]))
    else:
        print()


if __name__ == "__main__":
    main()
