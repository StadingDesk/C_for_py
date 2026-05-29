import sys


def camel_to_snake(s):
    # TODO: cada letra maiúscula -> "_" + minúscula
    pass


def main():
    if len(sys.argv) == 2:
        print(camel_to_snake(sys.argv[1]))
    else:
        print()


if __name__ == "__main__":
    main()
