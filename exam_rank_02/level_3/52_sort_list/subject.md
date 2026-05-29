# sort_list

Implemente `sort_list(lst, cmp)` que ordena a lista usando o comparador `cmp`:
`cmp(a, b)` devolve `True` quando `a` deve vir **antes ou junto** de `b`
(ex.: `lambda a, b: a <= b` para ordem crescente). Retorne a lista ordenada.

> Regra de treino: não use `sorted()`/`.sort()`. Implemente (ex.: bubble sort).

```python
sort_list([3, 1, 2], lambda a, b: a <= b)   # -> [1, 2, 3]
sort_list([3, 1, 2], lambda a, b: a >= b)   # -> [3, 2, 1]
```
