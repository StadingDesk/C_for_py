# ft_popen

Implemente a função:

```python
def ft_popen(file, argv, type):
```

A função deve lançar o executável `file` com os argumentos `argv` (use
`os.execvp`). Funciona como o `popen()` da libc:

- Se `type == 'r'`, retorna um **file descriptor** conectado à **saída** do comando.
- Se `type == 'w'`, retorna um fd conectado à **entrada** do comando.
- Em caso de erro ou parâmetro inválido, retorna `-1`.
- **Não vaze file descriptors!**

> Funções permitidas: `os.pipe`, `os.fork`, `os.dup2`, `os.execvp`, `os.close`,
> `os._exit`. (Inspirado no `ft_popen` em C — aqui usando o módulo `os`.)

O `main()` no arquivo é só para você testar; não precisa alterá-lo.

## Exemplo (o que o main de teste imprime)

```bash
$ python3 ft_popen.py
out:hello
-1
```
(o primeiro é a saída de `printf out:hello` lida pelo fd 'r'; o `-1` é o tipo inválido)
