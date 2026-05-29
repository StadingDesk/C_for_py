import sys
import os
import socket
import select
import signal


def handle(db, line):
    # TODO: processe um comando (POST/GET/DELETE) e retorne a string de resposta
    #   ("0", "0 <val>", "1" ou "2")
    pass


def main():
    if len(sys.argv) != 3:
        sys.exit(1)
    port = int(sys.argv[1])
    path = sys.argv[2]
    db = {}
    # TODO:
    #   1. se `path` existir, carregue o db dele
    #   2. registre SIGINT para salvar o db em `path` e sair
    #   3. crie o socket TCP em 127.0.0.1:port, escute, imprima "ready\n"
    #   4. use select() para atender conexões persistentes e responder comandos


if __name__ == "__main__":
    main()
