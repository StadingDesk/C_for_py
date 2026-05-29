import sys
import socket
import select


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("Wrong number of arguments\n")
        sys.exit(1)
    port = int(sys.argv[1])
    # TODO:
    #   - crie o socket TCP em 127.0.0.1:port (em erro: "Fatal error\n", exit 1)
    #   - escute e use select() para multiplexar servidor + clientes
    #   - atribua ids crescentes (0, 1, 2, ...) aos clientes
    #   - ao conectar:   broadcast "server: client %d just arrived\n"
    #   - ao receber:    para cada linha completa, broadcast "client %d: <linha>\n"
    #   - ao desconectar: broadcast "server: client %d just left\n"
    #   (broadcast = enviar a todos os OUTROS clientes)


if __name__ == "__main__":
    main()
