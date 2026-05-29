# print_bits

Programa que recebe um número (0–255) e imprime seus **8 bits** (binário), do mais
significativo ao menos, seguido de `\n`. Se argc != 2, só uma quebra de linha.

> Regra de treino: não use `bin()` nem format `f"{n:08b}"`.

```bash
$ python3 print_bits.py 2 | cat -e
00000010$
$ python3 print_bits.py 255 | cat -e
11111111$
```
