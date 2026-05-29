# rpn_calc

Escreva uma calculadora de **notação polonesa reversa** (RPN). Recebe uma
expressão como um único argumento, com tokens separados por espaço, e imprime o
resultado (inteiro) seguido de quebra de linha.

- Operadores: `+`  `-`  `*`  `/` (divisão inteira truncada em direção ao zero).
- Operandos podem ter mais de um dígito.
- Pode assumir que a expressão é válida.
- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 rpn_calc.py "3 4 +" | cat -e
7$
$ python3 rpn_calc.py "5 1 2 + 4 * + 3 -" | cat -e
14$
$ python3 rpn_calc.py "10 2 /" | cat -e
5$
```
