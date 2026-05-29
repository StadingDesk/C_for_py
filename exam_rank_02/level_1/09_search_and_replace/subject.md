# search_and_replace

Escreva um programa que recebe **3 argumentos**: uma string, e dois caracteres
`c1` e `c2`. Imprima a string substituindo todas as ocorrências de `c1` por `c2`,
seguida de quebra de linha.

- `c1` e `c2` devem ter exatamente 1 caractere cada. Se não tiverem, ou se argc
  for diferente de 4, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 search_and_replace.py "Hello world" l z | cat -e
Hezzo worzd$
$ python3 search_and_replace.py "Hello world" lo z | cat -e
$
$ python3 search_and_replace.py "Hello world" | cat -e
$
```
