# snake_to_camel

Programa que converte `snake_case` para `camelCase`: cada `_` é removido e a
próxima letra vira maiúscula. Termine com `\n`. Se argc != 2, só uma quebra de linha.

```bash
$ python3 snake_to_camel.py "my_variable_name" | cat -e
myVariableName$
$ python3 snake_to_camel.py "hello_world" | cat -e
helloWorld$
```
