# bigint

Crie uma classe `bigint` que armazena um inteiro **sem sinal de precisão arbitrária**
(grande demais para um int normal — guarde como string/lista de dígitos).

Deve suportar:
- construção a partir de `int` ou `str`;
- **adição** (`+`);
- **comparações** (`<`, `<=`, `>`, `>=`, `==`, `!=`);
- **"digitshift"** em base 10: `<<` desloca dígitos para a esquerda
  (`bigint(42) << 3 == 42000`) e `>>` para a direita (`bigint(1337) >> 2 == 13`);
- ser imprimível com `print` (base 10, **sem zeros à esquerda**).

> Dica de treino: faça a soma dígito a dígito (não converta tudo para `int`).

O `main()` (fornecido) exercita a classe. Saída esperada:

```bash
$ python3 bigint.py
a = 42
a + b = 63
b << 3 = 21000
d >> 2 = 13
big + 1 = 100000000000000000000
a < d: True
a == 42: True
d >= b: True
```
