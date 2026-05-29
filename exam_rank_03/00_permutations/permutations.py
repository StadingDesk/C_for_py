import sys


def permutations(s):
    # TODO: retorne a LISTA de todas as permutações de s em ordem lexicográfica
    #       (sem duplicatas). Dica: backtracking sobre os chars ordenados.
    pass


def main():
    if len(sys.argv) == 2:
        for p in permutations(sys.argv[1]):
            print(p)
    else:
        print()


if __name__ == "__main__":
    main()
