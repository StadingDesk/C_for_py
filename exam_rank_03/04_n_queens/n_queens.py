import sys


def n_queens(n):
    # TODO: retorne a LISTA de soluções (cada uma como string "c0 c1 ... c{n-1}")
    #       usando backtracking linha a linha, colunas em ordem crescente
    pass


def main():
    if len(sys.argv) == 2:
        for sol in n_queens(int(sys.argv[1])):
            print(sol)
    else:
        print()


if __name__ == "__main__":
    main()
