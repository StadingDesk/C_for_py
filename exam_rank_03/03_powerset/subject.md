# powerset

Escreva um programa que recebe um número-alvo e um conjunto de inteiros, e imprime
**todos os subconjuntos** cujos elementos **somam exatamente o alvo**, um
subconjunto por linha (números separados por espaço).

- Primeiro argumento = alvo; demais argumentos = os números do conjunto.
- A ordem de busca é: para cada número, primeiro tente incluí-lo, depois excluí-lo
  (assim a saída fica determinística — veja os testes).
- O subconjunto vazio (linha em branco) é válido se o alvo for 0.

## Exemplos

```bash
$ python3 powerset.py 5 1 2 3 4 5 | cat -e
1 4$
2 3$
5$
$ python3 powerset.py 3 1 2 3 | cat -e
1 2$
3$
```
