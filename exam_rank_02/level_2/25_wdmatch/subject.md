# wdmatch

Escreva um programa que recebe **duas strings**. Se for possível "escrever" a
primeira string usando os caracteres da segunda **na ordem em que aparecem**
(sem reusar posições), imprima a primeira string. Caso contrário, não imprima nada.
Sempre termine com quebra de linha.

- Se argc != 3, imprima apenas uma quebra de linha.

## Exemplos

```bash
$ python3 wdmatch.py "faya" "fgvvfdxcacpolfk" | cat -e
        # 'a' não aparece depois do segundo 'f' na ordem -> sem match
$ python3 wdmatch.py "quaranta" "qfqfsudpaykdoesomewthing dvtbxquaranta" | cat -e
quaranta$
$ python3 wdmatch.py "error" "anything" | cat -e
$
```
