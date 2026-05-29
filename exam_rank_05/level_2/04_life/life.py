import sys


def life(width, height, iterations, commands):
    # TODO: desenhe o estado inicial com a "caneta" (w/a/s/d/x), depois aplique
    #   `iterations` passos do Game of Life. Retorne a string do tabuleiro
    #   ('O' viva, ' ' morta), uma linha por linha.
    pass


def main():
    if len(sys.argv) == 5:
        w = int(sys.argv[1])
        h = int(sys.argv[2])
        it = int(sys.argv[3])
        print(life(w, h, it, sys.argv[4]))


if __name__ == "__main__":
    main()
