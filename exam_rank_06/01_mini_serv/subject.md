# mini_serv

Escreva um programa que escuta conexões numa porta em `127.0.0.1` e deixa os
clientes conversarem entre si (um mini chat):

```
python3 mini_serv.py <port>
```

- Sem argumento: escreva no stderr `Wrong number of arguments\n` e saia com status 1.
- Erro de syscall antes de aceitar conexões: `Fatal error\n` no stderr, status 1.

Comportamento:
- Cada cliente recebe um **id**: o primeiro recebe `0`, e cada novo recebe
  `último id + 1`.
- Quando um cliente conecta, envie a **todos os outros**:
  `server: client %d just arrived\n` (com o id do novo cliente).
- Quando um cliente envia uma mensagem, reenvie a todos os outros, prefixando
  **cada linha** com `client %d: `.
- Quando um cliente desconecta, envie a todos os outros:
  `server: client %d just left\n`.

O servidor deve ser **não-bloqueante** (use `select`). Não desconecte clientes
lentos.

> Funções: `socket`, `select` (módulos do Python). Use `nc` para testar.

## Exemplo (com 2 clientes via nc)

```
cliente 0 conecta
cliente 1 conecta   -> cliente 0 vê: "server: client 1 just arrived"
cliente 1 digita "hello" -> cliente 0 vê: "client 1: hello"
cliente 1 sai        -> cliente 0 vê: "server: client 1 just left"
```
