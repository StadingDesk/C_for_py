# mini_db

Escreva um programa que recebe como argumentos uma **porta** e um **caminho**:

```
python3 mini_db.py <port> <path>
```

O programa escuta conexões em `127.0.0.1` na porta dada. Quando estiver pronto
para aceitar conexões, imprime `ready\n` no stdout.

As conexões são **persistentes** (um cliente pode enviar vários comandos). Mantenha
um banco de dados chave-valor. Comandos (um por linha):

| Comando            | Descrição                       | Resposta                        |
|--------------------|---------------------------------|---------------------------------|
| `POST <key> <val>` | adiciona uma entrada            | `0`                             |
| `GET <key>`        | recupera uma entrada            | `0 <val>` ou `1` se não existe  |
| `DELETE <key>`     | apaga uma entrada               | `0` se apagou, `1` se não existe |
| (não reconhecido)  | —                               | `2`                             |

Chaves e valores não têm espaços. Cada resposta é seguida de `\n`.

**Persistência:** ao receber `SIGINT`, salve o banco no arquivo `<path>` e saia.
Ao iniciar, se o arquivo existir, carregue-o.

> Funções: `socket`, `select`, `signal` (módulos do Python). Use `nc` para testar.

## Exemplo

```bash
$ python3 mini_db.py 1111 .save &
$ printf 'POST A B\nGET A\nGET C\nDELETE A\nBLA\n' | nc -q1 localhost 1111 | cat -e
0$
0 B$
1$
0$
2$
```
