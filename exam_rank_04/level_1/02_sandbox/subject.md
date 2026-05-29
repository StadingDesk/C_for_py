# sandbox

Implemente a função:

```python
def sandbox(f, timeout, verbose):
```

A função testa se `f` é uma função "boazinha" ou "malvada". Rode `f()` em um
**processo filho** e analise como ele termina:

- Retorne `1` se `f` é "nice" (terminou normalmente, código de saída 0).
- Retorne `0` se `f` é "bad": terminada por um sinal (segfault, abort…), saiu com
  código diferente de 0, ou estourou o `timeout` (em segundos).
- Retorne `-1` em caso de erro interno.
- **Não deixe processos zumbis.**

Se `verbose` for `True`, imprima a mensagem apropriada:
```
Nice function!
Bad function: exited with code <código>
Bad function: <descrição do sinal>
Bad function: timed out after <timeout> seconds
```

> Funções permitidas: `os.fork`, `os.waitpid`, `os._exit`, `signal.alarm`,
> `signal.signal`, `os.kill`, `signal.strsignal`, `os.WIFSIGNALED`, etc.

## Exemplo (saída do main de teste)

```bash
$ python3 sandbox.py
Nice function!
Bad function: exited with code 42
Bad function: Segmentation fault
Bad function: timed out after 1 seconds
```
