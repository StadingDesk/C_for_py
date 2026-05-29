# flood_fill

Implemente `flood_fill(grid, begin)` (o clássico "balde de tinta").

- `grid`: lista de strings (cada string é uma linha do mapa).
- `begin`: tupla `(x, y)` — coluna `x`, linha `y` — o ponto de partida.
- A função pega o caractere em `grid[y][x]` e troca por `'F'` **toda a região
  conexa** (ligada na horizontal/vertical, sem diagonais) que tem esse mesmo
  caractere a partir de `begin`.
- Retorne o novo mapa como **lista de strings** (não modifique a entrada).

## Exemplo

```python
grid = [
    "wwwww",
    "wwwww",
    "wwwww",
    "wcccw",
    "wwwww",
]
flood_fill(grid, (1, 3))
# -> ["wwwww", "wwwww", "wwwww", "wFFFw", "wwwww"]
```
Só a faixa de `c` conexa virou `F`; os `w` ao redor não mudam.
