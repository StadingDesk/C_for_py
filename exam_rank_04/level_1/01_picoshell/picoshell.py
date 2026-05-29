import os


def picoshell(cmds):
    # TODO: execute um pipeline conectando stdout de um cmd ao stdin do próximo.
    #   cmds = lista de listas (argv). Retorne 0 em sucesso, 1 em erro.
    #   Feche todos os fds e espere todos os filhos.
    pass


def main():
    print("test1:")
    picoshell([["echo", "squalala"], ["sed", "s/a/b/g"]])
    print("test2:")
    picoshell([["printf", "one\ntwo\nthree\n"], ["grep", "t"]])


if __name__ == "__main__":
    main()
