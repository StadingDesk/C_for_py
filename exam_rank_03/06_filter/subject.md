# filter

Implemente `ft_filter(text, needle)` que retorna `text` com **toda ocorrência** de
`needle` substituída por `*` (um `*` por caractere de `needle`). As ocorrências
são procuradas da esquerda para a direita, sem sobreposição.

> No exame em C, o texto vem do stdin e `needle` é o argumento; aqui é uma função.

```python
ft_filter("hello world", "o")   # -> "hell* w*rld"
ft_filter("aaa", "aa")          # -> "**a"
ft_filter("abc", "x")           # -> "abc"
```
