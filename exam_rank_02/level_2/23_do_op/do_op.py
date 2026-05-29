import sys


def do_op(a, op, b):
    # TODO: retorne a STRING a ser impressa (resultado, "0", ou mensagem de erro)
    # dica: trunque a divisão/módulo em direção ao zero (estilo C)
    pass


def main():
    if len(sys.argv) == 4:
        print(do_op(int(sys.argv[1]), sys.argv[2], int(sys.argv[3])))
    else:
        print()


if __name__ == "__main__":
    main()
