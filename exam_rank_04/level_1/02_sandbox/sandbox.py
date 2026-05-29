import os
import signal


def sandbox(f, timeout, verbose):
    # TODO: rode f() em um processo filho. Retorne 1 se "nice" (exit 0),
    #   0 se "bad" (sinal, exit != 0, ou timeout), -1 em erro.
    #   Se verbose, imprima a mensagem apropriada. Não deixe zumbis.
    pass


def main():
    def nice():
        pass

    def bad_exit():
        raise SystemExit(42)

    def bad_signal():
        os.kill(os.getpid(), signal.SIGSEGV)

    def bad_timeout():
        while True:
            pass

    sandbox(nice, 2, True)
    sandbox(bad_exit, 2, True)
    sandbox(bad_signal, 2, True)
    sandbox(bad_timeout, 1, True)


if __name__ == "__main__":
    main()
