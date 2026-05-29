# Treino Python — Exam Rank 02 & 03 (adaptado da 42)

Exercícios clássicos dos exames da 42 (originalmente em C) **adaptados para Python**,
para treinar agora que o cursus migrou para Python.

## ⚡ Modo examshell (recomendado)

Um "examshell"/"grademe" em Python (inspirado no `42_examshell` e no `Grademe`):
sorteia um exercício, mostra o enunciado, e corrige sua solução automaticamente.

```bash
make                       # abre o menu interativo
# ou
python3 examshell.py
python3 examshell.py rank02 1     # entra direto no Rank 02, nível 1
python3 examshell.py rank03       # entra direto no Rank 03
```

Dentro do shell: você escolhe rank/nível, ele **sorteia** um exercício e cria um
arquivo em `rendu/<exercício>/`. Edite esse arquivo e use os comandos:

| Comando   | Ação                                            |
|-----------|-------------------------------------------------|
| `test`    | corrige sua solução (compara com o gabarito)    |
| `next`    | sorteia outro exercício                          |
| `subject` | mostra o enunciado de novo                        |
| `reset`   | zera o arquivo (volta ao template)               |
| `menu`    | volta ao menu                                     |
| `exit`    | sai                                               |

Correção avulsa (sem o menu):
```bash
python3 examshell.py grade do_op      # corrige rendu/do_op/do_op.py
make grade EX=do_op
```

Se preferir estudar os exercícios "na mão" (sem o shell), continue abaixo. 👇

## Como funciona

Cada exercício fica numa pasta com 3 partes:

```
exam_rank_02/level_1/00_first_word/
├── subject.md        ← o enunciado (o que precisa fazer)
└── first_word.py     ← VOCÊ escreve a solução aqui (tem TODO marcado)
```

O **gabarito** (resposta) fica separado em `gabarito/` pra você não cair na tentação.
Os **testes** ficam em `test_level_X.py`.

## Formato dos exercícios

Igual aos exames da 42, a maioria é um **programa de linha de comando**:
recebe argumentos via `sys.argv` e imprime o resultado no `stdout`.

Exemplo:
```bash
python3 first_word.py "between c and d"
# saída: between
```

## Rodando os testes

Precisa do pytest (`pip install pytest`). Na raiz da pasta de treino:

```bash
# testar um nível inteiro
pytest exam_rank_02/level_1/ -v

# testar um exercício só
pytest exam_rank_02/level_1/test_level_1.py -k first_word -v
```

Os testes rodam o SEU arquivo (não o gabarito). Verde = passou na moulinette. 🟢

## Regra do jogo (pra treinar de verdade)

- Não olhe o gabarito antes de tentar.
- Cuide dos **edge cases** (a moulinette da 42 é cruel): nº de argumentos errado,
  string vazia, espaços/tabs múltiplos, caracteres não-alfabéticos, etc.
- Quando os testes passarem, compare seu código com o `gabarito/` pra ver outras formas.

## Conteúdo

- [x] Exam Rank 02 — Nível 1 (20): first_word, fizzbuzz, ft_strlen, ft_swap,
      ft_putstr, repeat_alpha, rev_print, rot_13, rotone, search_and_replace,
      ulstr, ft_strcpy, alpha_mirror, camel_to_snake, snake_to_camel, print_bits,
      reverse_bits, swap_bits, ft_strcspn, ft_strdup
- [x] Exam Rank 02 — Nível 2 (15): ft_atoi, ft_strcmp, ft_strrev, do_op,
      last_word, wdmatch, max, inter, union, is_power_of_2, add_prime_sum,
      paramsum, hidenp, rstr_capitalizer, ft_list_size
- [x] Exam Rank 02 — Nível 3 (13): epur_str, expand_str, ft_atoi_base, ft_range,
      ft_rrange, pgcd, lcm, print_hex, str_capitalizer, tab_mult, ft_list_foreach,
      ft_list_remove_if, sort_list
- [x] Exam Rank 02 — Nível 4 (7): ft_split, ft_itoa, sort_int_tab, rev_wstr,
      rostring, fprime, flood_fill
- [x] Exam Rank 03 (9): permutations, rpn_calc, powerset, n_queens, broken_gnl,
      filter, scanf, rip, tsp
- [x] Exam Rank 04 (5): ft_popen, picoshell, sandbox (processos/pipes/sinais),
      argo (JSON), vbc (calculadora com erros)
- [x] Exam Rank 05 (5): vect2, bigint, polyset (classes/OOP), bsq, life (grades)
- [x] Exam Rank 06 (2): mini_db, mini_serv (servidores TCP com `socket`/`select`)

**Total: 76 exercícios** (cobertura completa do `42_examshell`), com **~600 casos de
teste** no total. Todos com gabarito validado (passam 100% com a solução de
referência). O Rank 06 tem testadores cliente/servidor próprios no examshell
(`python3 examshell.py grade mini_serv`).

> Nota: o **examshell** (`python3 examshell.py`) é o corretor principal e cobre os
> 76. Os arquivos `pytest` (`test_level_*.py`) cobrem só o conjunto inicial do
> Rank 02 — use o examshell para os exercícios novos.

## Rodar TUDO de uma vez

```bash
pytest -v          # roda todos os níveis e ranks
pytest exam_rank_02/ -v
pytest exam_rank_03/ -v
```
