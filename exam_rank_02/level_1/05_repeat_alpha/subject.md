# repeat_alpha

Escreva um programa que recebe uma string e a imprime **repetindo cada letra**
um número de vezes igual à sua posição no alfabeto:
`a`→1x, `b`→2x, ..., `z`→26x (mesma regra para maiúsculas).

- Caracteres não-alfabéticos são impressos como estão (1x).
- Termine com uma quebra de linha.
- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 repeat_alpha.py "abc" | cat -e
abbccc$
$ python3 repeat_alpha.py "Hello World!" | cat -e
Heeellllllooooooooooooooo            (... veja regra) 
$ python3 repeat_alpha.py "" | cat -e
$
```
> Dica: `Hello` → H(8x) e(5x) l(12x) l(12x) o(15x). Espaço e `!` ficam 1x.
