# rotone

Igual ao rot_13, mas deslocando cada letra **apenas 1 posição** (ROT1):
`a`→`b`, `z`→`a`, `Z`→`A`. Resto inalterado.

- Termine com uma quebra de linha.
- Se argc != 2, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 rotone.py "abc" | cat -e
bcd$
$ python3 rotone.py "My horse is amazing." | cat -e
Nz ipstf jt bnbABjoh.$        # (z->a wrap; veja sua saída real)
$ python3 rotone.py "zzZ" | cat -e
aaA$
```
