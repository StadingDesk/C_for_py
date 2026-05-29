# camel_to_snake

Programa que converte `camelCase` para `snake_case`: cada letra maiúscula vira
`_` + minúscula. Termine com `\n`. Se argc != 2, só uma quebra de linha.

```bash
$ python3 camel_to_snake.py "myVariableName" | cat -e
my_variable_name$
$ python3 camel_to_snake.py "helloWorld" | cat -e
hello_world$
```
