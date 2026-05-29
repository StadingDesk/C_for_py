# do_op

Escreva um programa que recebe **3 argumentos**: um número, um operador e outro
número, e imprime o resultado da operação seguido de quebra de linha.

- Operadores: `+`  `-`  `*`  `/`  `%`
- Aritmética **inteira**, truncando em direção ao zero (igual ao C):
  `-7 / 2 = -3`, `-7 % 2 = -1`.
- Se o número de argumentos não for 3, imprima apenas uma quebra de linha.
- Se o operador for inválido, imprima `0` + quebra de linha.
- Divisão por zero → `stop : division by zero`; módulo por zero →
  `stop : modulo by zero` (cada um com quebra de linha).

## Exemplos

```bash
$ python3 do_op.py 1 + 1 | cat -e
2$
$ python3 do_op.py 42 / 0 | cat -e
stop : division by zero$
$ python3 do_op.py 1 p 1 | cat -e
0$
$ python3 do_op.py 1 + | cat -e
$
```
