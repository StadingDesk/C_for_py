# vect2

Crie uma classe `vect2` representando um vetor matemático de dimensão 2 (com ints).

Ela deve suportar:
- **adição** e **subtração** entre vetores;
- **multiplicação por escalar** (dos dois lados): `vect2(2,2) * 2 == vect2(4,4)` e `2 * vect2(2,2)`;
- **negação** unária (`-v`);
- indexação com `[]` (componentes 0 e 1), inclusive **atribuição** (`v[0] = 9`);
- comparação `==` e `!=`;
- ser "imprimível": `print(v)` deve sair no formato `{x, y}`.

> Em C++ isso é feito com sobrecarga de operadores; em Python use os métodos
> `__add__`, `__sub__`, `__mul__`, `__rmul__`, `__neg__`, `__getitem__`,
> `__setitem__`, `__eq__`, `__ne__`, `__repr__`.

O `main()` (fornecido) exercita a classe. Saída esperada:

```bash
$ python3 vect2.py
v1: {0, 0}
v2: {1, 2}
v2 + v3: {3, 5}
v3 - v2: {1, 1}
v2 * 3: {3, 6}
3 * v2: {3, 6}
-v3: {-2, -3}
v2[0], v2[1]: 1 2
apos v2[0]=9: {9, 2}
v2 == v3: False
v2 != v3: True
```
