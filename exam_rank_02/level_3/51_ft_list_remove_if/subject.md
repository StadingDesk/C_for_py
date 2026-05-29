# ft_list_remove_if

Implemente `ft_list_remove_if(lst, ref, cmp)` que retorna uma **nova lista** sem os
elementos `x` para os quais `cmp(x, ref) == 0` (ou seja, "iguais" a `ref` segundo
o comparador, no estilo do C onde `cmp` devolve 0 quando são iguais).

```python
ft_list_remove_if([1, 2, 3, 2, 1], 2, lambda a, b: 0 if a == b else 1)
# -> [1, 3, 1]
```
