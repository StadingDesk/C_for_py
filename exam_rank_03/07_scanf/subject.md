# scanf (mini)

Implemente `ft_scanf(s, fmt)` — um `scanf` simplificado. Faça o parse de `s`
segundo o formato `fmt` e retorne a **lista** dos valores lidos.

Especificadores suportados:
- `%d` — pula espaços e lê um inteiro (com sinal opcional);
- `%s` — pula espaços e lê até o próximo espaço em branco;
- `%c` — lê exatamente um caractere.
- um **espaço** no formato casa com zero ou mais espaços em `s`;
- qualquer outro caractere literal precisa casar exatamente.

Pare ao primeiro descasamento (retornando o que já leu).

```python
ft_scanf("42 hello", "%d %s")   # -> [42, "hello"]
ft_scanf("x=5", "x=%d")         # -> [5]
ft_scanf("ab", "%c%c")          # -> ["a", "b"]
ft_scanf("nope", "%d")          # -> []
```
