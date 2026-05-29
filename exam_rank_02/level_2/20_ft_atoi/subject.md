# ft_atoi

Implemente `ft_atoi(s)` que converte o início da string `s` em um inteiro,
imitando o `atoi` do C:

- Ignora espaços em branco no começo (` \t\n\v\f\r`).
- Aceita um sinal opcional `+` ou `-`.
- Lê os dígitos até encontrar um caractere não-numérico e para.
- Se não houver dígitos, retorna `0`.

> Regra de treino: NÃO use `int()`.

## Exemplos

```python
ft_atoi("42")          # -> 42
ft_atoi("   -42abc")   # -> -42
ft_atoi("+7")          # -> 7
ft_atoi("abc")         # -> 0
ft_atoi("  0042")      # -> 42
```
