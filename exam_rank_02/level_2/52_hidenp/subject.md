# hidenp

Programa que recebe duas strings e imprime `1` se a primeira está "escondida" na
segunda (é uma **subsequência** dela, na ordem), senão `0`. Termine com `\n`.
Se argc != 3, imprima só uma quebra de linha.

```bash
$ python3 hidenp.py "fgex.;" "tygfgdxfdec.;'" | cat -e
1$
$ python3 hidenp.py "abc" "acb" | cat -e
0$
$ python3 hidenp.py "" "qwerty" | cat -e
1$
```
