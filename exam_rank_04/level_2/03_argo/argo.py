import sys


def argo(s):
    # TODO: parse o JSON em `s` (números, strings, mapas) e retorne a string
    #   re-serializada. Em erro, levante ValueError com a mensagem apropriada:
    #   "Unexpected token '<c>'" ou "Unexpected end of input".
    pass


def main():
    if len(sys.argv) != 2:
        return
    try:
        print(argo(sys.argv[1]))
    except ValueError as e:
        print(str(e))


if __name__ == "__main__":
    main()
