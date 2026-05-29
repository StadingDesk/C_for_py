# putstr

Escreva um programa que recebe **uma string** como argumento e a imprime no
`stdout`, **sem** quebra de linha no final.

- Se o número de argumentos não for exatamente 1, não imprima nada.

## Exemplos

```bash
$ python3 putstr.py "Hello world" | cat -e
Hello world$        # (o '$' é o cat -e; não há \n antes dele)
$ python3 putstr.py | cat -e
$
```
