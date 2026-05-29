# polyset (bag / set com herança)

Você recebe duas classes-base já prontas:
- `array_bag`: um "bag" (saco/multiconjunto) usando uma lista por baixo.
- `tree_bag`: um bag usando uma árvore binária de busca (BST).

**Parte 1:** implemente `searchable_array_bag(array_bag)` e
`searchable_tree_bag(tree_bag)` — que herdam dos bags e adicionam o método de
busca `has(x)` (retorna `True`/`False`).

**Parte 2:** implemente a classe `set` que **embrulha** um searchable bag e o
transforma em um conjunto: `add(x)` só adiciona se ainda não existir (retorna
`True` se adicionou, `False` se já existia); além de `has(x)` e `size()`.

O `main()` (fornecido) exercita as duas implementações. Saída esperada:

```bash
$ python3 polyset.py
array add 5: True
array add 3: True
array add 5 again: False
array size: 2
array has 3: True
array has 9: False
tree add 5: True
tree add 3: True
tree add 5 again: False
tree size: 2
tree has 3: True
tree has 9: False
```
