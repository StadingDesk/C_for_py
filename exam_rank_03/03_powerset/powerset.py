import sys


def powerset(target, nums):
    # TODO: retorne a LISTA de subconjuntos (como strings "a b c") que somam target
    #       ordem: para cada número, incluir antes de excluir
    pass


def main():
    if len(sys.argv) >= 2:
        target = int(sys.argv[1])
        nums = [int(x) for x in sys.argv[2:]]
        for sub in powerset(target, nums):
            print(sub)
    else:
        print()


if __name__ == "__main__":
    main()
