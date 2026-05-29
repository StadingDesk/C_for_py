# ft_split

Implemente `ft_split(s)` que divide a string `s` em uma **lista de palavras**,
usando espaços, tabs (`\t`) e quebras de linha (`\n`) como separadores.

- Separadores consecutivos não geram palavras vazias.
- Retorne `[]` se não houver palavras.

> Regra de treino: NÃO use `s.split()`.

## Exemplos

```python
ft_split("hello world")        # -> ["hello", "world"]
ft_split("  a\tb\nc  ")        # -> ["a", "b", "c"]
ft_split("")                   # -> []
ft_split("   ")                # -> []
```
