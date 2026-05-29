# tsp (traveling salesman)

Programa que lê uma lista de pontos (coordenadas) e imprime o comprimento do
**menor ciclo** que passa por todos os pontos e volta ao início, com 2 casas
decimais.

A entrada (passada como um único argumento) tem uma linha por ponto, no formato
`x, y`.

> Com poucos pontos dá pra fazer força bruta (testar todas as permutações).

```bash
$ python3 tsp.py "0, 0
0, 1
1, 1
1, 0"
4.00
$ python3 tsp.py "0, 0"
0.00
```
