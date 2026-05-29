import sys


def hidenp(s1, s2):
    # TODO: retorne "1" se s1 é subsequência de s2, senão "0"
    pass


def main():
    if len(sys.argv) == 3:
        print(hidenp(sys.argv[1], sys.argv[2]))
    else:
        print()


if __name__ == "__main__":
    main()
