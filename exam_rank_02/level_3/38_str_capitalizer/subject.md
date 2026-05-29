# str_capitalizer

Escreva um programa que recebe **um ou mais** argumentos (strings). Para cada
argumento, imprima-o com a **primeira letra de cada palavra em maiúscula** e o
**resto em minúscula**, cada resultado em sua própria linha.

- Uma palavra começa após um caractere que não é letra nem dígito.
- Se não houver argumentos, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 str_capitalizer.py "hello WORLD" | cat -e
Hello World$
$ python3 str_capitalizer.py "first" "second sentence HERE" | cat -e
First$
Second Sentence Here$
$ python3 str_capitalizer.py "1ab2 cd" | cat -e
1ab2 Cd$
```
