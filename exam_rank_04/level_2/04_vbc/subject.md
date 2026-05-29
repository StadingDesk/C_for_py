# vbc (calculadora com tratamento de erros)

Escreva `vbc(s)` que avalia uma expressão matemática e retorna o resultado.

- Operações: `+` e `*`, com parênteses (precedência usual: `*` antes de `+`).
- **Todos os valores são dígitos de 0 a 9** (um único dígito por número).
- Não há espaços.
- Em caso de símbolo inesperado ou parêntese mal colocado, levante
  `ValueError("Unexpected token '<c>'")`; se for o fim da entrada,
  `ValueError("Unexpected end of input")`.

O `main()` lê de `sys.argv[1]` e imprime o resultado ou a mensagem de erro.

## Exemplos

```bash
$ python3 vbc.py '1'            -> 1
$ python3 vbc.py '2+3'          -> 5
$ python3 vbc.py '3*4+5'        -> 17
$ python3 vbc.py '3+4*5'        -> 23
$ python3 vbc.py '(3+4)*5'      -> 35
$ python3 vbc.py '1+'           -> Unexpected end of input
$ python3 vbc.py '1+2)'         -> Unexpected token ')'
```
