import sys


def search_and_replace(s, c1, c2):
    # TODO: troque toda ocorrência de c1 por c2 em s
    pass


def main():
    if len(sys.argv) == 4 and len(sys.argv[2]) == 1 and len(sys.argv[3]) == 1:
        print(search_and_replace(sys.argv[1], sys.argv[2], sys.argv[3]))
    else:
        print()


if __name__ == "__main__":
    main()
