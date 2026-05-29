# permutations

Escreva um programa que recebe uma string e imprime **todas as suas permutações**,
em **ordem lexicográfica** (crescente), uma por linha.

- Se houver caracteres repetidos, não imprima permutações duplicadas.
- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 permutations.py "abc" | cat -e
abc$
acb$
bac$
bca$
cab$
cba$
$ python3 permutations.py "a" | cat -e
a$
```
