# ulstr

Escreva um programa que recebe uma string e a imprime com as **maiúsculas e
minúsculas trocadas** (upper↔lower), seguida de quebra de linha.

- Caracteres não-alfabéticos ficam inalterados.
- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 ulstr.py "Hello World!" | cat -e
hELLO wORLD!$
$ python3 ulstr.py "ABC abc 123" | cat -e
abc ABC 123$
```
