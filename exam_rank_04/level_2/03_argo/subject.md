# argo (parser JSON)

Implemente a função `argo(s)` que faz o **parse** de um JSON contido na string `s`
e retorna a string **re-serializada** (deve sair idêntica à entrada, fora os erros).

Trate apenas:
- **Números**: inteiros simples (como `scanf("%d")`).
- **Strings**: com escape apenas para `\\` e `\"` (nada de `\n`, `\u`, …).
- **Mapas**: `{"chave":valor, ...}`.
- **Não** trate espaços — considere-os tokens inválidos.

Em caso de erro, levante `ValueError` com a mensagem:
- `Unexpected token '<c>'` — token inesperado, ou
- `Unexpected end of input` — fim inesperado.

O `main()` lê a expressão de `sys.argv[1]`, imprime o resultado ou a mensagem de erro.

## Exemplos

```bash
$ python3 argo.py '1'
1
$ python3 argo.py '"bonjour"'
"bonjour"
$ python3 argo.py '{"tomatoes":42,"potatoes":234}'
{"tomatoes":42,"potatoes":234}
$ python3 argo.py '{"no value?":}'
Unexpected token '}'
$ python3 argo.py '"unfinished'
Unexpected end of input
```
