# rip

Programa que recebe uma string com parênteses (e outros caracteres) e remove o
**mínimo de parênteses** necessário para deixá-la balanceada, imprimindo **todas as
soluções distintas** (uma por linha, em ordem alfabética).

```bash
$ python3 rip.py "()())()" | cat -e
(())()$
()()()$
$ python3 rip.py "(a)())()" | cat -e
(a())()$
(a)()()$
$ python3 rip.py "))((" | cat -e
$
```
(no último, a única solução balanceada é a string vazia)
