# last_word

Escreva um programa que recebe uma string e imprime sua **última palavra**,
seguida de quebra de linha. Palavras são delimitadas por espaços/tabs.

- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 last_word.py "this is sparta" | cat -e
sparta$
$ python3 last_word.py "  lorem,ipsum   " | cat -e
lorem,ipsum$
$ python3 last_word.py "  " | cat -e
$
```
