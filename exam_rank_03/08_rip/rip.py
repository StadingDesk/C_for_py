import sys


def rip(s):
    # TODO: remova o mínimo de parênteses para balancear; retorne a LISTA de
    #   todas as soluções distintas (ordenadas). Dica: BFS por nível de remoções.
    pass


def main():
    if len(sys.argv) == 2:
        for r in rip(sys.argv[1]):
            print(r)
    else:
        print()


if __name__ == "__main__":
    main()
