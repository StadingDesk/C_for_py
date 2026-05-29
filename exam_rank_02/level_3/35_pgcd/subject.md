# pgcd

Escreva um programa que recebe **dois inteiros positivos** e imprime o seu
**MDC** (máximo divisor comum / PGCD), seguido de quebra de linha.

- Se algum dos números for 0, imprima `0`.
- Se argc != 3, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 pgcd.py 42 12 | cat -e
6$
$ python3 pgcd.py 17 5 | cat -e
1$
$ python3 pgcd.py 100 0 | cat -e
0$
```
