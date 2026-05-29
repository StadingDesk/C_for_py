# ft_list_foreach

Implemente `ft_list_foreach(lst, f)` que aplica a função `f` a cada elemento da
lista e retorna uma **nova lista** com os resultados (`[f(x) for x in lst]`, mas
escrito na mão).

> No exame em C era uma lista ligada percorrida com um ponteiro de função.

```python
ft_list_foreach([1, 2, 3], lambda x: x * 2)   # -> [2, 4, 6]
ft_list_foreach([], lambda x: x)              # -> []
```
