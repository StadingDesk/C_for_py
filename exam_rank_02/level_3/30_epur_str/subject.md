# epur_str

Escreva um programa que recebe uma string e a imprime "limpa": as palavras
separadas por **um único espaço**, sem espaços no começo nem no fim.
Termine com quebra de linha.

- Palavras são separadas por um ou mais espaços/tabs.
- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 epur_str.py "   Batman and    Robin    " | cat -e
Batman and Robin$
$ python3 epur_str.py "  " | cat -e
$
```
