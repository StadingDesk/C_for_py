# print_hex

Escreva um programa que recebe um número **decimal não-negativo** e imprime seu
valor em **hexadecimal minúsculo** (sem o prefixo `0x`), seguido de quebra de linha.

- Se argc != 2, imprima apenas uma quebra de linha.

> Regra de treino: NÃO use `hex()` nem format `f"{n:x}"`.

## Exemplos

```bash
$ python3 print_hex.py 42 | cat -e
2a$
$ python3 print_hex.py 255 | cat -e
ff$
$ python3 print_hex.py 0 | cat -e
0$
```
