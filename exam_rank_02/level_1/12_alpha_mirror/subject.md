# alpha_mirror

Programa que recebe uma string e a imprime "espelhada" no alfabeto: `a`↔`z`,
`b`↔`y`, … (maiúsculas idem). Não-letras ficam iguais. Termine com `\n`.
Se argc != 2, imprima só uma quebra de linha.

```bash
$ python3 alpha_mirror.py "abc" | cat -e
zyx$
$ python3 alpha_mirror.py "Hello, World!" | cat -e
Svool, Dliow!$
```
