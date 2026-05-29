# ft_atoi_base

Implemente `ft_atoi_base(s, base)` que converte a string `s`, escrita na base
`base` (entre 2 e 16), para um inteiro decimal.

- Dígitos válidos: `0-9` e `a-f` (aceite maiúsculas também).
- Ignore espaços no começo e aceite sinais `+`/`-`.
- Pare no primeiro caractere inválido para a base.

> Regra de treino: NÃO use `int(s, base)`.

## Exemplos

```python
ft_atoi_base("ff", 16)    # -> 255
ft_atoi_base("101", 2)    # -> 5
ft_atoi_base("-7", 8)     # -> -7
ft_atoi_base("1g", 16)    # -> 1   (para no 'g')
```
