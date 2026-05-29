# life (Game of Life)

Simule o Jogo da Vida do Conway. A função `life(width, height, iterations, commands)`
recebe as dimensões do tabuleiro, o número de iterações, e uma sequência de
**comandos** que desenham o estado inicial.

Imagine uma caneta começando no canto superior esquerdo. Cada comando é:
- `w` `a` `s` `d` → move a caneta para cima, esquerda, baixo, direita.
- `x` → levanta/abaixa a caneta (começa/para de desenhar).

Quando a caneta está abaixada, a célula sob ela fica **viva**. Depois de desenhar,
aplique `iterations` passos do Game of Life e devolva o tabuleiro: célula viva = `O`,
morta = espaço. Células fora do tabuleiro são consideradas mortas.

> No exame original a entrada vem do stdin; aqui passamos os comandos como o
> **4º argumento** para facilitar os testes.

O `main()` lê `width height iterations commands` de `sys.argv` e imprime o resultado.

## Exemplos

```bash
$ python3 life.py 3 3 0 dxss
O
O
O
$ python3 life.py 3 3 1 dxss
(linha vazia)
OOO
(linha vazia)
```
