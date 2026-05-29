# fprime

Escreva um programa que recebe um inteiro positivo e imprime sua **decomposição
em fatores primos**, em ordem crescente, separados por `*`. Termine com quebra
de linha.

- Para `1`, imprima `1`. Para um primo, imprima o próprio número.
- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 fprime.py 42 | cat -e
2*3*7$
$ python3 fprime.py 8 | cat -e
2*2*2$
$ python3 fprime.py 13 | cat -e
13$
$ python3 fprime.py 1 | cat -e
1$
```
