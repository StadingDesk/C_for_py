# rostring

Escreva um programa que recebe uma string e a imprime "girada uma palavra": a
**primeira palavra vai para o final**, e o resultado sai com as palavras
separadas por um único espaço (sem espaços extras). Termine com quebra de linha.

- Se não houver palavras (ou argc != 2), imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 rostring.py "Hello you how are you" | cat -e
you how are you Hello$
$ python3 rostring.py "  abc   def ghi " | cat -e
def ghi abc$
$ python3 rostring.py "single" | cat -e
single$
```
