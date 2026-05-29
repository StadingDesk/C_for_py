# rstr_capitalizer

Como o `str_capitalizer`, mas coloca em **maiúscula a ÚLTIMA letra de cada palavra**
e o resto em minúscula. Recebe um ou mais argumentos; imprime cada um em sua linha.
Sem argumentos → só uma quebra de linha.

```bash
$ python3 rstr_capitalizer.py "hello WORLD" | cat -e
hellO worlD$
$ python3 rstr_capitalizer.py "first" "two words" | cat -e
firsT$
twO wordS$
```
