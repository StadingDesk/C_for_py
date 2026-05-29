# ft_strcspn

Implemente `ft_strcspn(s1, s2)` (como o `strcspn` do C): retorna o tamanho do
trecho inicial de `s1` que **não** contém nenhum caractere de `s2`.

```python
ft_strcspn("hello", "l")     # -> 2   (para no primeiro 'l')
ft_strcspn("hello", "xyz")   # -> 5   (nenhum char de s2 aparece)
ft_strcspn("hello", "h")     # -> 0
```
