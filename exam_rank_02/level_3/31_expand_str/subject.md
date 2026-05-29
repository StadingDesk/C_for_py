# expand_str

Igual ao epur_str, mas separando as palavras por **três espaços** (em vez de um),
sem espaços nas bordas. Termine com quebra de linha.

- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 expand_str.py "Batman and   Robin" | cat -e
Batman   and   Robin$
$ python3 expand_str.py "   " | cat -e
$
```
