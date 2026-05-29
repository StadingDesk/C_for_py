# picoshell

Implemente a função:

```python
def picoshell(cmds):
```

O objetivo é executar um **pipeline** (como num shell): conectar a saída de cada
comando à entrada do próximo.

- `cmds` é uma lista de comandos; cada comando é uma lista `argv` (pronta para
  `os.execvp`, sendo `cmd[0]` o nome do programa).
- Se ocorrer qualquer erro, retorne `1` (fechando todos os fds antes).
- Caso contrário, espere **todos** os filhos e retorne `0`.

> Funções permitidas: `os.close`, `os.fork`, `os.waitpid`, `os._exit`,
> `os.execvp`, `os.dup2`, `os.pipe`.

O `main()` é só para testar.

## Exemplo (saída do main de teste)

```bash
$ python3 picoshell.py
test1:
squblblb
test2:
two
three
```
(`echo squalala | sed s/a/b/g` → `squblblb`; `printf "one\ntwo\nthree" | grep t`)
