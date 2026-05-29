import sys


def add_prime_sum(n):
    # TODO: retorne a soma de todos os primos <= n
    pass


def main():
    if len(sys.argv) == 2:
        print(add_prime_sum(int(sys.argv[1])))
    else:
        print("0")


if __name__ == "__main__":
    main()
