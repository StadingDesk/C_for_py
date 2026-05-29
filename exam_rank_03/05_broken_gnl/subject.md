# broken_gnl (get_next_line)

Implemente `gnl(s)` que simula um `get_next_line`: dada a string `s` (o conteúdo
de um "arquivo"), retorne a **lista de linhas**, onde **cada linha inclui o `\n`**
no final (exceto a última, se o conteúdo não terminar em `\n`).

```python
gnl("a\nb\nc")   # -> ["a\n", "b\n", "c"]
gnl("a\nb\n")    # -> ["a\n", "b\n"]
gnl("")          # -> []
gnl("noeol")     # -> ["noeol"]
```
