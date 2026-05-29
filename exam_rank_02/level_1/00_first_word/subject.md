# first_word

Escreva um programa que recebe **uma string** como argumento e mostra sua
**primeira palavra**, seguida de uma quebra de linha (`\n`).

- Uma "palavra" é delimitada por espaços e/ou tabs.
- Se o número de argumentos não for exatamente 1, mostre apenas uma quebra de linha.

## Exemplos

```bash
$ python3 first_word.py "FOR PONY" | cat -e
FOR$
$ python3 first_word.py "this        ...is sparta, then again, maybe not" | cat -e
this$
$ python3 first_word.py "   " | cat -e
$
$ python3 first_word.py "a" "b" | cat -e
$
$ python3 first_word.py | cat -e
$
```
