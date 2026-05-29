# ft_strcmp

Implemente `ft_strcmp(s1, s2)` igual ao `strcmp` do C:

- Compara as duas strings caractere por caractere.
- Retorna a diferença (`ord(a) - ord(b)`) do primeiro caractere diferente.
- Retorna `0` se forem iguais.

> Regra de treino: NÃO use os operadores `==`, `<`, `>` diretamente entre as
> strings inteiras; compare char a char.

## Exemplos

```python
ft_strcmp("abc", "abc")   # -> 0
ft_strcmp("abc", "abd")   # -> -1   (ord('c') - ord('d'))
ft_strcmp("abc", "ab")    # -> 99   (ord('c') - 0)
ft_strcmp("", "")         # -> 0
```
