# is_power_of_2

Implemente `is_power_of_2(n)` que retorna `True` se `n` for uma potência de 2
(1, 2, 4, 8, 16, ...) e `False` caso contrário.

- `1` é potência de 2 (2^0). `0` e negativos retornam `False`.

> Dica: pense no truque `n & (n - 1)`.

## Exemplos

```python
is_power_of_2(1)    # -> True
is_power_of_2(16)   # -> True
is_power_of_2(12)   # -> False
is_power_of_2(0)    # -> False
```
