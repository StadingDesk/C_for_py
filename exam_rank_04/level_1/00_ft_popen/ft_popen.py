import os


def ft_popen(file, argv, type):
    # TODO: implemente um popen.
    #   type 'r' -> retorna fd para LER a saída do comando
    #   type 'w' -> retorna fd para ESCREVER na entrada do comando
    #   erro/parâmetro inválido -> retorna -1. Não vaze fds!
    pass


def main():
    # main de teste (fornecido) — não precisa alterar
    fd = ft_popen("printf", ["printf", "out:hello"], 'r')
    if fd != -1:
        data = b""
        while True:
            chunk = os.read(fd, 1024)
            if not chunk:
                break
            data += chunk
        os.close(fd)
        os.wait()
        print(data.decode())
    print(ft_popen("ls", ["ls"], 'z'))


if __name__ == "__main__":
    main()
