# n_queens

Escreva um programa que recebe um inteiro `n` e imprime **todas as soluções** do
problema das N rainhas em um tabuleiro `n x n`.

- Cada solução é uma linha com `n` números: a **coluna** (0-indexada) da rainha em
  cada linha, de cima para baixo, separados por espaço.
- Ordem: busca por backtracking começando na linha 0, testando colunas em ordem
  crescente.
- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplo

```bash
$ python3 n_queens.py 4 | cat -e
1 3 0 2$
2 0 3 1$
```
(Para n=4 existem exatamente 2 soluções.)
