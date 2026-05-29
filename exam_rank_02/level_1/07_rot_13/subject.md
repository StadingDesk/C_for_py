# rot_13

Escreva um programa que recebe uma string e a imprime aplicando **ROT13**:
cada letra é substituída pela que está 13 posições à frente no alfabeto
(volta ao início ao passar de `z`). Maiúsculas continuam maiúsculas.

- Caracteres não-alfabéticos ficam inalterados.
- Termine com uma quebra de linha.
- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 rot_13.py "abc" | cat -e
nop$
$ python3 rot_13.py "My horse is Amazing." | cat -e
Zl ubefr vf Nznmvat.$
$ python3 rot_13.py "n" | cat -e
a$
```
