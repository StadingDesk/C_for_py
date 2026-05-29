#!/usr/bin/env python3
"""
py_examshell — um "examshell"/"grademe" em Python para treinar os exames da 42
(versão adaptada para o novo currículo Python).

Inspirado no 42_examshell e no Grademe. Sorteia um exercício do pool escolhido,
mostra o enunciado, cria um arquivo em `rendu/` para você resolver e corrige
comparando a sua saída com a solução de referência (o gabarito).

Uso:
    python3 examshell.py                 # menu interativo
    python3 examshell.py rank02 1        # entra direto no Rank 02, nível 1
    python3 examshell.py rank03          # entra direto no Rank 03
    python3 examshell.py grade <nome>    # corrige rendu/<nome>/<arquivo>.py
"""
import copy
import importlib.util
import random
import socket
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
RENDU = BASE / "rendu"

# ----------------------------------------------------------------------
# Cores ANSI
# ----------------------------------------------------------------------
class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    GREY = "\033[90m"


def color(txt, *codes):
    return "".join(codes) + str(txt) + C.RESET


# ----------------------------------------------------------------------
# Registro de exercícios:
#   nome -> dict(rank, level, kind, func, cases)
#     kind = "func" (compara retorno) ou "prog" (compara stdout via subprocess)
#     func = nome da função (só para kind="func")
#     cases = func -> lista de tuplas de argumentos
#             prog -> lista de listas de argv (strings)
# ----------------------------------------------------------------------
GRID = ["wwwww", "wwwww", "wwwww", "wcccw", "wwwww"]
GRID2 = ["ccc", "cwc", "ccc"]

REGISTRY = {
    # ---------------- Rank 02 - Nível 1 ----------------
    "first_word": dict(rank="rank02", level="1", kind="prog", cases=[
        ["FOR PONY"], ["this        ...is sparta"], ["   "], ["lorem"],
        ["a\tb c"], [""], [], ["a", "b"]]),
    "fizzbuzz": dict(rank="rank02", level="1", kind="prog", cases=[[]]),
    "ft_strlen": dict(rank="rank02", level="1", kind="func", func="ft_strlen", cases=[
        ("",), ("42",), ("hello!",), ("a b\tc",), ("x" * 100,), (" ",),
        ("\t\n",), ("a",)]),
    "ft_swap": dict(rank="rank02", level="1", kind="func", func="ft_swap", cases=[
        (1, 2), ("x", "y"), (0, 0), (-5, 5), (7, 7), (1000000, -3), ("a", "a")]),
    "ft_putstr": dict(rank="rank02", level="1", kind="prog", cases=[
        ["Hello world"], [""], ["a"], ["with spaces 123"], ["!@#"], [], ["a", "b"]]),
    "repeat_alpha": dict(rank="rank02", level="1", kind="prog", cases=[
        ["abc"], ["Hello World!"], [""], ["z Z a A"], ["42!"], ["zZ"], ["Bb"],
        ["abcdefghijklmnopqrstuvwxyz"], ["   "], []]),
    "rev_print": dict(rank="rank02", level="1", kind="prog", cases=[
        ["zaz"], ["Hello world"], [""], ["abc123"], ["a"], ["  ab  "],
        ["a\tb"], ["racecar"], []]),
    "rot_13": dict(rank="rank02", level="1", kind="prog", cases=[
        ["abc"], ["My horse is Amazing."], ["nN"], ["123!"], [""],
        ["Zz"], ["mMnN"], ["abcdefghijklmnopqrstuvwxyz"], ["a", "b"]]),
    "rotone": dict(rank="rank02", level="1", kind="prog", cases=[
        ["abc"], ["zzZ"], ["My horse."], ["123!"], [""], ["azAZ"], ["yz YZ"], []]),
    "search_and_replace": dict(rank="rank02", level="1", kind="prog", cases=[
        ["Hello world", "l", "z"], ["abcabc", "a", "X"], ["no match", "Z", "Q"],
        ["a a a", " ", "_"], ["xyzx", "x", "x"], ["edge", "e", "E"],
        ["Hello world", "lo", "z"], ["Hello world"], ["a", "b", "c", "d"], []]),
    "ulstr": dict(rank="rank02", level="1", kind="prog", cases=[
        ["Hello World!"], ["ABC abc 123"], [""], ["MiXeD"], ["!@#$"], ["a"], ["Z"], []]),
    "ft_strcpy": dict(rank="rank02", level="1", kind="func", func="ft_strcpy", cases=[
        ("",), ("42born",), ("a b\tc",), ("long string here",), ("x",),
        ("   ",), ("with\nnewline",), ("UPPER lower 123",)]),
    "alpha_mirror": dict(rank="rank02", level="1", kind="prog", cases=[
        ["abc"], ["Hello, World!"], [""], ["xyz"], ["azAZ"], ["mn MN"],
        ["abcdefghijklmnopqrstuvwxyz"], []]),
    "camel_to_snake": dict(rank="rank02", level="1", kind="prog", cases=[
        ["myVariableName"], ["helloWorld"], ["ABC"], ["AlreadyCamel"],
        ["nocaps"], ["a1B2c3"], [""], []]),
    "snake_to_camel": dict(rank="rank02", level="1", kind="prog", cases=[
        ["my_variable_name"], ["hello_world"], ["_a_b"], ["trailing_"],
        ["a__b"], ["nounderscore"], [""], []]),
    "print_bits": dict(rank="rank02", level="1", kind="prog", cases=[
        ["2"], ["255"], ["0"], ["170"], ["1"], ["128"], ["85"], ["127"], []]),
    "reverse_bits": dict(rank="rank02", level="1", kind="func", func="reverse_bits", cases=[
        (1,), (2,), (0,), (255,), (170,), (128,), (64,), (85,), (3,), (127,)]),
    "swap_bits": dict(rank="rank02", level="1", kind="func", func="swap_bits", cases=[
        (0xF0,), (0x12,), (0,), (255,), (0xAB,), (0x0F,), (0x10,), (0x01,), (0x42,)]),
    "ft_strcspn": dict(rank="rank02", level="1", kind="func", func="ft_strcspn", cases=[
        ("hello", "l"), ("hello", "xyz"), ("hello", "h"), ("", "abc"), ("abc", ""),
        ("hello", "ol"), ("abcdef", "f"), ("12345", "0123456789")]),
    "ft_strdup": dict(rank="rank02", level="1", kind="func", func="ft_strdup", cases=[
        ("",), ("42born",), ("a b\tc",), ("x",), ("   ",), ("a" * 50,), ("Hi!\n",)]),

    # ---------------- Rank 02 - Nível 2 ----------------
    "ft_atoi": dict(rank="rank02", level="2", kind="func", func="ft_atoi", cases=[
        ("42",), ("   -42abc",), ("+7",), ("abc",), ("  0042",), ("-0",), ("",),
        ("  12 34",), ("-",), ("+-5",), ("2147483648",), ("   ",), ("  +999x",), ("007",)]),
    "ft_strcmp": dict(rank="rank02", level="2", kind="func", func="ft_strcmp", cases=[
        ("abc", "abc"), ("abc", "abd"), ("abc", "ab"), ("", ""), ("ab", "abc"),
        ("z", "a"), ("", "a"), ("a", ""), ("Hello", "Hello"), ("ABC", "abc")]),
    "ft_strrev": dict(rank="rank02", level="2", kind="func", func="ft_strrev", cases=[
        ("abc",), ("",), ("42!",), ("racecar",), ("a",), ("ab cd",), ("x" * 20,)]),
    "do_op": dict(rank="rank02", level="2", kind="prog", cases=[
        ["1", "+", "1"], ["42", "/", "0"], ["5", "%", "0"], ["1", "p", "1"],
        ["-7", "/", "2"], ["-7", "%", "2"], ["10", "*", "3"], ["9", "-", "20"],
        ["7", "%", "-3"], ["-9", "/", "-2"], ["0", "*", "5"], ["1000000", "*", "1000000"],
        ["1", "+"], []]),
    "last_word": dict(rank="rank02", level="2", kind="prog", cases=[
        ["this is sparta"], ["  lorem,ipsum   "], ["  "], ["single"], [""],
        ["a\tb\tc"], ["   end   "], []]),
    "wdmatch": dict(rank="rank02", level="2", kind="prog", cases=[
        ["faya", "fgvvfdxcacpolfk"],
        ["quaranta", "qfqfsudpaykdoesomewthing dvtbxquaranta"],
        ["error", "anything"], ["abc", "aXbXc"], ["abc", "abc"], ["", "xyz"],
        ["xyz", ""], ["a"], []]),
    "max": dict(rank="rank02", level="2", kind="func", func="ft_max", cases=[
        ([1, 5, 3],), ([-4, -2, -9],), ([],), ([7],), ([0, 0, 0],),
        ([1, 2, 3, 4],), ([4, 3, 2, 1],), ([5, 9, 9, 2],), ([-1, 1000000, 0],)]),
    "inter": dict(rank="rank02", level="2", kind="prog", cases=[
        ["padinton", "paris"], ["ddf6vewg64f", "gtwthgdwthdwftemf"], ["rien", ""],
        ["abc", "abc"], ["abc", "xyz"], ["", "abc"], ["aabbcc", "abc"], []]),
    "union": dict(rank="rank02", level="2", kind="prog", cases=[
        ["zpadinton", "paris"], ["ddf6vewg64f", "gtwthgdwthdwftemf"], ["rien", ""],
        ["", ""], ["abc", "abc"], ["aabb", "bbcc"], ["", "xyz"], []]),
    "is_power_of_2": dict(rank="rank02", level="2", kind="func", func="is_power_of_2", cases=[
        (1,), (2,), (4,), (8,), (16,), (1024,), (0,), (-2,), (12,), (3,), (6,)]),
    "add_prime_sum": dict(rank="rank02", level="2", kind="prog", cases=[
        ["5"], ["10"], ["1"], ["2"], ["20"], ["0"], ["3"], ["100"], ["13"], []]),
    "paramsum": dict(rank="rank02", level="2", kind="prog", cases=[
        [], ["a"], ["a", "b", "c"], ["x", "y"], ["1", "2", "3", "4", "5"], ["one"]]),
    "hidenp": dict(rank="rank02", level="2", kind="prog", cases=[
        ["fgex.;", "tygfgdxfdec.;'"], ["abc", "acb"], ["", "qwerty"],
        ["abc", "aXbXc"], ["abc", "abc"], ["abcd", "abc"], ["xyz", "axbycz"],
        ["", ""], ["a"], []]),
    "rstr_capitalizer": dict(rank="rank02", level="2", kind="prog", cases=[
        ["hello WORLD"], ["first", "two words"], ["1ab2 cd"], ["a-b c"],
        ["ALLCAPS"], ["x"], ["multi", "word arg", "three"], []]),
    "ft_list_size": dict(rank="rank02", level="2", kind="func", func="ft_list_size", cases=[
        ([1, 2, 3],), ([],), (list(range(10)),), ([42],), (list(range(100)),)]),

    # ---------------- Rank 02 - Nível 3 ----------------
    "epur_str": dict(rank="rank02", level="3", kind="prog", cases=[
        ["   Batman and    Robin    "], ["  "], ["solo"], ["a b c"],
        ["a\t\tb"], ["already clean here"], ["x"], [""], []]),
    "expand_str": dict(rank="rank02", level="3", kind="prog", cases=[
        ["Batman and   Robin"], ["   "], ["x"], ["  lead and trail  "],
        ["a\tb\tc"], ["one"], [""], []]),
    "ft_atoi_base": dict(rank="rank02", level="3", kind="func", func="ft_atoi_base", cases=[
        ("ff", 16), ("101", 2), ("-7", 8), ("1g", 16), ("  +2a", 16), ("777", 8),
        ("0", 10), ("FF", 16), ("11111111", 2), ("-1a", 16), ("zzz", 16), ("123", 10)]),
    "ft_range": dict(rank="rank02", level="3", kind="func", func="ft_range", cases=[
        (1, 3), (3, 1), (5, 5), (-2, 2), (0, 0), (1, 10), (-5, -1), (10, 1), (-3, 3)]),
    "ft_rrange": dict(rank="rank02", level="3", kind="func", func="ft_rrange", cases=[
        (1, 3), (3, 1), (5, 5), (-2, 2), (0, 0), (1, 10), (-5, -1), (10, 1)]),
    "pgcd": dict(rank="rank02", level="3", kind="prog", cases=[
        ["42", "12"], ["17", "5"], ["100", "0"], ["48", "36"], ["7", "7"],
        ["13", "1"], ["1071", "462"], ["0", "9"], ["42"], []]),
    "lcm": dict(rank="rank02", level="3", kind="prog", cases=[
        ["4", "6"], ["7", "5"], ["9", "0"], ["12", "18"], ["6", "6"], ["1", "7"],
        ["0", "5"], ["100", "60"], ["3"]]),
    "print_hex": dict(rank="rank02", level="3", kind="prog", cases=[
        ["42"], ["255"], ["0"], ["16"], ["4096"], ["1"], ["15"], ["256"], ["65535"], []]),
    "str_capitalizer": dict(rank="rank02", level="3", kind="prog", cases=[
        ["hello WORLD"], ["first", "second sentence HERE"], ["1ab2 cd"], ["a-b c"],
        ["ALLCAPS lower"], ["x"], ["...dots..."], []]),
    "tab_mult": dict(rank="rank02", level="3", kind="prog", cases=[
        ["9"], ["1"], ["0"], ["7"], ["-3"], ["12"], ["100"], []]),
    "ft_list_foreach": dict(rank="rank02", level="3", kind="func", func="ft_list_foreach", cases=[
        ([1, 2, 3], (lambda x: x * 2)), ([], (lambda x: x)), ([5, 6], (lambda x: x + 1)),
        ([1, 2, 3, 4], (lambda x: x * x)), (["a", "b"], (lambda x: x.upper())),
        ([7], (lambda x: -x))]),
    "ft_list_remove_if": dict(rank="rank02", level="3", kind="func", func="ft_list_remove_if", cases=[
        ([1, 2, 3, 2, 1], 2, (lambda a, b: 0 if a == b else 1)),
        ([1, 2, 3], 9, (lambda a, b: 0 if a == b else 1)),
        ([5, 5, 5], 5, (lambda a, b: 0 if a == b else 1)),
        ([], 1, (lambda a, b: 0 if a == b else 1)),
        ([1, 2, 3], 1, (lambda a, b: 0 if a == b else 1)),
        ([1, 2, 3], 3, (lambda a, b: 0 if a == b else 1))]),
    "sort_list": dict(rank="rank02", level="3", kind="func", func="sort_list", cases=[
        ([3, 1, 2], (lambda a, b: a <= b)), ([3, 1, 2], (lambda a, b: a >= b)),
        ([], (lambda a, b: a <= b)), ([5, 5, 1], (lambda a, b: a <= b)),
        ([1, 2, 3], (lambda a, b: a <= b)), ([3, 2, 1], (lambda a, b: a <= b)),
        ([42], (lambda a, b: a <= b)), ([-1, -5, 0, 3], (lambda a, b: a <= b))]),

    # ---------------- Rank 02 - Nível 4 ----------------
    "ft_split": dict(rank="rank02", level="4", kind="func", func="ft_split", cases=[
        ("hello world",), ("  a\tb\nc  ",), ("",), ("   ",), ("one",),
        ("a  b   c",), ("\tlead\ttab\t",), ("trailing \n",), ("multi\nline\ntext",)]),
    "ft_itoa": dict(rank="rank02", level="4", kind="func", func="ft_itoa", cases=[
        (42,), (-123,), (0,), (7,), (-1,), (1000000,), (10,), (-10,), (9,),
        (100,), (-999999,)]),
    "sort_int_tab": dict(rank="rank02", level="4", kind="func", func="sort_int_tab", cases=[
        ([3, 1, 2],), ([5, -1, 0, -9, 4],), ([],), ([1],), ([2, 2, 1],),
        ([1, 2, 3, 4],), ([4, 3, 2, 1],), ([7, 7, 7],), ([-3, -1, -2],),
        ([100, -100, 0],)]),
    "rev_wstr": dict(rank="rank02", level="4", kind="prog", cases=[
        ["you are kind"], ["  Hello   World  "], ["solo"], ["a\tb\tc"],
        ["   "], ["two words"], [""], []]),
    "rostring": dict(rank="rank02", level="4", kind="prog", cases=[
        ["Hello you how are you"], ["  abc   def ghi "], ["single"], ["   "],
        ["two words"], ["a b c d"], [""], []]),
    "fprime": dict(rank="rank02", level="4", kind="prog", cases=[
        ["42"], ["8"], ["13"], ["1"], ["100"], ["97"], ["2"], ["3"], ["4"],
        ["1024"], ["999983"], []]),
    "flood_fill": dict(rank="rank02", level="4", kind="func", func="flood_fill", cases=[
        (GRID, (1, 3)), (GRID2, (0, 0)), (["ab", "cd"], (0, 0)),
        (["aaa", "aaa", "aaa"], (1, 1)), (["xyz"], (0, 0)),
        (["a"], (0, 0)), (["wwww", "wwww"], (0, 0)), (GRID, (0, 0))]),

    # ---------------- Rank 03 ----------------
    "permutations": dict(rank="rank03", level="-", kind="prog", cases=[
        ["abc"], ["a"], ["ab"], ["dcba"], ["aab"], ["abcd"], ["aa"], ["xyz"], []]),
    "rpn_calc": dict(rank="rank03", level="-", kind="prog", cases=[
        ["3 4 +"], ["5 1 2 + 4 * + 3 -"], ["10 2 /"], ["7 3 -"], ["2 3 4 * *"],
        ["20 3 /"], ["42"], ["3 5 -"], ["-7 2 /"], ["100 10 / 5 *"]]),
    "powerset": dict(rank="rank03", level="-", kind="prog", cases=[
        ["5", "1", "2", "3", "4", "5"], ["3", "1", "2", "3"], ["0", "1", "2"],
        ["10", "2", "4", "6", "8"], ["7", "1", "2"], ["6", "1", "2", "3"], ["1", "1"]]),
    "n_queens": dict(rank="rank03", level="-", kind="prog", cases=[
        ["4"], ["1"], ["5"], ["6"], ["2"], ["3"], ["0"], ["8"], []]),
    "broken_gnl": dict(rank="rank03", level="-", kind="func", func="gnl", cases=[
        ("a\nb\nc",), ("a\nb\n",), ("",), ("noeol",), ("\n\n",), ("one\n",),
        ("\n",), ("a\n\nb",)]),
    "filter": dict(rank="rank03", level="-", kind="func", func="ft_filter", cases=[
        ("hello world", "o"), ("aaa", "aa"), ("abc", "x"), ("", "a"),
        ("mississippi", "ss"), ("aaaa", "a"), ("abcabc", "abc"), ("xx", "xx"), ("hi", "")]),
    "scanf": dict(rank="rank03", level="-", kind="func", func="ft_scanf", cases=[
        ("42 hello", "%d %s"), ("x=5", "x=%d"), ("ab", "%c%c"), ("nope", "%d"),
        ("  7", "%d"), ("1 2 3", "%d %d %d"), ("a=b", "a=%s"), ("-15", "%d"), ("xy", "%cz")]),
    "rip": dict(rank="rank03", level="-", kind="prog", cases=[
        ["()())()"], ["(a)())()"], ["))(("], ["()"], ["((("], ["(())"], [""],
        ["a"], [")("]]),
    "tsp": dict(rank="rank03", level="-", kind="prog", cases=[
        ["0, 0\n0, 1\n1, 1\n1, 0"], ["0, 0"], ["0, 0\n3, 0\n0, 4"], ["0,0\n1,1\n2,2"],
        ["0, 0\n5, 0"], ["0, 0\n2, 0\n2, 2\n0, 2\n1, 5"]]),

    # ---------------- Rank 04 - Nível 1 (processos/pipes/sinais) ----------------
    "ft_popen": dict(rank="rank04", level="1", kind="prog", cases=[[]]),
    "picoshell": dict(rank="rank04", level="1", kind="prog", cases=[[]]),
    "sandbox": dict(rank="rank04", level="1", kind="prog", cases=[[]]),

    # ---------------- Rank 04 - Nível 2 (parsing) ----------------
    "argo": dict(rank="rank04", level="2", kind="prog", cases=[
        ["1"], ['"bonjour"'], ['{"tomatoes":42,"potatoes":234}'],
        ['{"recursion":{"recursion":"x"}}'], ['"unfinished'], ['{"no value?":}'],
        ["42"], ["{}"], ['"a\\"b"'], ['{"a":1,"b":{"c":2}}'], ["abc"],
        ["-5"], ['"back\\\\slash"'], ['{"k":"v","n":3}'], [""], ['{"a":1,}']]),
    "vbc": dict(rank="rank04", level="2", kind="prog", cases=[
        ["1"], ["2+3"], ["3*4+5"], ["3+4*5"], ["(3+4)*5"], ["1+"], ["1+2)"],
        ["(1)"], ["(((((((3)))))))"], ["1+2+3+4+5"], ["(1+2"], ["9*9"],
        ["(2+3)*(4+5)"], ["*5"], [""], ["2**3"]]),

    # ---------------- Rank 05 - Nível 1 (classes / OOP) ----------------
    "vect2": dict(rank="rank05", level="1", kind="prog", cases=[[]]),
    "bigint": dict(rank="rank05", level="1", kind="prog", cases=[[]]),
    "polyset": dict(rank="rank05", level="1", kind="prog", cases=[[]]),

    # ---------------- Rank 05 - Nível 2 (algoritmos de grade) ----------------
    "bsq": dict(rank="rank05", level="2", kind="prog", cases=[
        ["9 . o x\n...........................\n....o......................\n"
         "............o..............\n...........................\n"
         "....o......................\n...............o...........\n"
         "...........................\n......o..............o.....\n"
         "..o.......o................"],
        ["3 . o x\n...\n.o.\n..."],
        ["1 . o x\n....."],
        ["2 . . x\n..\n.."],          # caracteres repetidos -> map error
        ["3 . o x\n...\n..\n..."],     # larguras diferentes -> map error
        ["2 . o x\noo\noo"],          # tudo obstáculo -> sem quadrado
        ["1 . o x\n."],               # 1x1 vazio
        ["2 . o x\n..\n.."],          # 2x2 tudo vazio
    ]),
    "life": dict(rank="rank05", level="2", kind="prog", cases=[
        ["3", "3", "0", "dxss"], ["3", "3", "1", "dxss"], ["3", "3", "2", "dxss"],
        ["5", "5", "0", "sdxddssaaww"], ["10", "6", "0", "sdxssdswdxddddsxaadwxwdxwaa"],
        ["3", "3", "3", "dxss"], ["5", "5", "1", "sdxddssaaww"], ["3", "3", "0", ""]]),

    # ---------------- Rank 06 (servidores TCP — testador próprio) ----------------
    "mini_db": dict(rank="rank06", level="-", kind="custom", checker="mini_db"),
    "mini_serv": dict(rank="rank06", level="-", kind="custom", checker="mini_serv"),
}


# ----------------------------------------------------------------------
# Localização de arquivos
# ----------------------------------------------------------------------
def find_dir(name):
    """Encontra a pasta do exercício `name` na árvore de treino."""
    roots = (list((BASE / "exam_rank_02").glob("level_*")) +
             [BASE / "exam_rank_03"] +
             list((BASE / "exam_rank_04").glob("level_*")) +
             list((BASE / "exam_rank_05").glob("level_*")) +
             [BASE / "exam_rank_06"])
    for root in roots:
        if not root.exists():
            continue
        for d in root.iterdir():
            if d.is_dir() and d.name.endswith("_" + name):
                return d
    return None


def solfile_name(d):
    """Nome do arquivo .py do exercício (o template) dentro da pasta `d`."""
    for f in d.iterdir():
        if f.suffix == ".py":
            return f.name
    return None


def gabarito_path(d, solfile):
    return d.parent / "gabarito" / solfile


# ----------------------------------------------------------------------
# Carregar módulo de um arquivo
# ----------------------------------------------------------------------
_load_counter = 0


def load_module(path):
    global _load_counter
    _load_counter += 1
    modname = "m%d_%s" % (_load_counter, path.stem)
    spec = importlib.util.spec_from_file_location(modname, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ----------------------------------------------------------------------
# Construir a referência executável (programa) a partir do gabarito + main do template
# ----------------------------------------------------------------------
def build_reference_prog(d, solfile):
    gab_src = gabarito_path(d, solfile).read_text()
    tmpl_src = (d / solfile).read_text()
    idx = tmpl_src.find("def main(")
    main_part = tmpl_src[idx:] if idx != -1 else ""
    return "import sys\n\n\n" + gab_src + "\n\n" + main_part


def run_script(path, args):
    res = subprocess.run(
        [sys.executable, str(path), *args],
        capture_output=True, text=True, timeout=10,
    )
    return res.stdout


# ----------------------------------------------------------------------
# Testadores de rede (Rank 06) — cliente/servidor
# ----------------------------------------------------------------------
def _free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def _connect(port, tries=60):
    for _ in range(tries):
        try:
            c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            c.connect(("127.0.0.1", port))
            return c
        except OSError:
            time.sleep(0.05)
    return None


def _recv(sock, timeout=2.0):
    sock.settimeout(timeout)
    data = b""
    try:
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            data += chunk
            sock.settimeout(0.2)
    except (socket.timeout, OSError):
        pass
    return data.decode(errors="replace")


def _diff(what, expected, got):
    return ("Falhou em: %s\n" % what +
            "%sEsperado:%s %r\n" % (C.GREEN, C.RESET, expected) +
            "%sRecebido:%s %r" % (C.RED, C.RESET, got))


def check_mini_serv(rendu_file):
    # 1) erro de argumentos
    res = subprocess.run([sys.executable, str(rendu_file)],
                         capture_output=True, text=True, timeout=10)
    if res.returncode != 1 or res.stderr != "Wrong number of arguments\n":
        return False, _diff("sem argumentos (stderr/exit)",
                            "Wrong number of arguments\\n + exit 1",
                            "exit=%d stderr=%r" % (res.returncode, res.stderr))
    # 2) protocolo de chat
    port = _free_port()
    proc = subprocess.Popen([sys.executable, str(rendu_file), str(port)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    a = b = None
    try:
        a = _connect(port)
        if a is None:
            return False, "O servidor não aceitou conexões na porta %d." % port
        time.sleep(0.2)
        b = _connect(port)
        if b is None:
            return False, "O servidor não aceitou a 2ª conexão."
        msg = _recv(a)
        if msg != "server: client 1 just arrived\n":
            return False, _diff("client 0 ao conectar client 1",
                                "server: client 1 just arrived\n", msg)
        b.sendall(b"hello\n")
        msg = _recv(a)
        if msg != "client 1: hello\n":
            return False, _diff("mensagem de client 1 -> client 0",
                                "client 1: hello\n", msg)
        a.sendall(b"hi\n")
        msg = _recv(b)
        if msg != "client 0: hi\n":
            return False, _diff("mensagem de client 0 -> client 1",
                                "client 0: hi\n", msg)
        b.close()
        b = None
        msg = _recv(a)
        if msg != "server: client 1 just left\n":
            return False, _diff("client 0 quando client 1 sai",
                                "server: client 1 just left\n", msg)
        return True, "protocolo OK (args, arrival, mensagem, left)"
    finally:
        for c in (a, b):
            try:
                if c:
                    c.close()
            except OSError:
                pass
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()


def _wait_ready(proc, timeout=4.0):
    import selectors
    sel = selectors.DefaultSelector()
    sel.register(proc.stdout, selectors.EVENT_READ)
    end = time.time() + timeout
    while time.time() < end:
        if sel.select(0.1):
            line = proc.stdout.readline()
            return line.decode().strip() == "ready"
    return False


def _send_recv(sock, msg):
    sock.sendall(msg.encode())
    return _recv(sock)


def check_mini_db(rendu_file):
    import os
    import signal
    import tempfile
    port = _free_port()
    fd, save = tempfile.mkstemp(prefix="minidb_")
    os.close(fd)
    os.remove(save)

    def start():
        p = subprocess.Popen([sys.executable, str(rendu_file), str(port), save],
                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if not _wait_ready(p):
            return None
        return p

    proc = proc2 = None
    try:
        proc = start()
        if proc is None:
            return False, "Servidor não imprimiu 'ready' / não iniciou."
        c = _connect(port)
        if c is None:
            return False, "Não consegui conectar na porta %d." % port
        steps = [
            ("POST A B\n", "0\n"),
            ("POST B C\n", "0\n"),
            ("GET A\n", "0 B\n"),
            ("GET C\n", "1\n"),
            ("DELETE A\n", "0\n"),
            ("DELETE C\n", "1\n"),
            ("UNKNOWN_CMD\n", "2\n"),
        ]
        for msg, expected in steps:
            got = _send_recv(c, msg)
            if got != expected:
                return False, _diff("comando %r" % msg.strip(), expected, got)
        c.close()
        # persistência: SIGINT salva e sai; reinicia e carrega
        proc.send_signal(signal.SIGINT)
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            return False, "Servidor não salvou/saiu ao receber SIGINT."
        proc = None
        proc2 = start()
        if proc2 is None:
            return False, "Servidor não reiniciou após salvar."
        c2 = _connect(port)
        if c2 is None:
            return False, "Não reconectei após reiniciar."
        got = _send_recv(c2, "GET B\n")
        c2.close()
        if got != "0 C\n":
            return False, _diff("persistência: GET B após reiniciar", "0 C\n", got)
        return True, "protocolo + persistência OK"
    finally:
        for p in (proc, proc2):
            if p:
                p.terminate()
                try:
                    p.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    p.kill()
        try:
            os.remove(save)
        except OSError:
            pass


CHECKERS = {
    "mini_serv": check_mini_serv,
    "mini_db": check_mini_db,
}


# ----------------------------------------------------------------------
# Correção
# ----------------------------------------------------------------------
def grade(name):
    """Retorna (ok: bool, mensagem: str)."""
    info = REGISTRY.get(name)
    if info is None:
        return False, "Exercício desconhecido: %s" % name

    d = find_dir(name)
    if d is None:
        return False, "Pasta do exercício não encontrada."
    solfile = solfile_name(d)

    rendu_file = RENDU / name / solfile
    if not rendu_file.exists():
        return False, "Arquivo não encontrado: %s\nEscreva sua solução lá primeiro." % rendu_file

    if info["kind"] == "func":
        return _grade_func(name, info, d, solfile, rendu_file)
    if info["kind"] == "custom":
        return CHECKERS[info["checker"]](rendu_file)
    return _grade_prog(name, info, d, solfile, rendu_file)


def _fmt(v):
    return repr(v)


def _grade_func(name, info, d, solfile, rendu_file):
    fn = info["func"]
    gab_mod = load_module(gabarito_path(d, solfile))
    try:
        usr_mod = load_module(rendu_file)
    except Exception as e:
        return False, "Erro ao carregar seu arquivo: %s" % e

    if not hasattr(usr_mod, fn):
        return False, "Sua solução precisa definir a função `%s`." % fn

    for args in info["cases"]:
        expected = getattr(gab_mod, fn)(*copy.deepcopy(args))
        try:
            got = getattr(usr_mod, fn)(*copy.deepcopy(args))
        except Exception as e:
            return False, "Sua função levantou um erro com %s(%s):\n  %s" % (
                fn, ", ".join(_fmt(a) for a in args), e)
        if got != expected:
            msg = (
                "Entrada:  %s(%s)\n" % (fn, ", ".join(_fmt(a) for a in args)) +
                "%sEsperado:%s %s\n" % (C.GREEN, C.RESET, _fmt(expected)) +
                "%sSeu:    %s %s" % (C.RED, C.RESET, _fmt(got))
            )
            return False, msg
    return True, "%d casos OK" % len(info["cases"])


def _grade_prog(name, info, d, solfile, rendu_file):
    ref_src = build_reference_prog(d, solfile)
    ref_file = RENDU / name / ".reference.py"
    ref_file.write_text(ref_src)
    try:
        for args in info["cases"]:
            expected = run_script(ref_file, args)
            try:
                got = run_script(rendu_file, args)
            except subprocess.TimeoutExpired:
                return False, "TIMEOUT (loop infinito?) com argumentos: %s" % args
            if got != expected:
                shown = " ".join(_fmt(a) for a in args) if args else "(sem argumentos)"
                msg = (
                    "Argumentos: %s\n" % shown +
                    "%sEsperado:%s %s\n" % (C.GREEN, C.RESET, _fmt(expected)) +
                    "%sSeu:    %s %s" % (C.RED, C.RESET, _fmt(got))
                )
                return False, msg
        return True, "%d casos OK" % len(info["cases"])
    finally:
        ref_file.unlink(missing_ok=True)


# ----------------------------------------------------------------------
# Preparar rendu e mostrar enunciado
# ----------------------------------------------------------------------
def prepare(name):
    d = find_dir(name)
    solfile = solfile_name(d)
    dest_dir = RENDU / name
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / solfile
    if not dest.exists():
        dest.write_text((d / solfile).read_text())  # copia o template
    return d, solfile, dest


def show_subject(d, name, dest):
    subject = (d / "subject.md").read_text()
    print("\033[2J\033[H", end="")  # clear
    print(color("=" * 70, C.CYAN))
    print(color("  Exercício sorteado: %s" % name, C.CYAN, C.BOLD))
    print(color("=" * 70, C.CYAN))
    print(subject)
    print(color("-" * 70, C.GREY))
    print(color("  Escreva sua solução em: ", C.YELLOW) + color(str(dest), C.BOLD))
    print(color("  Comandos: ", C.YELLOW) +
          "test (corrigir) | next (outro) | subject (rever) | reset (zerar) | menu | exit")
    print(color("-" * 70, C.GREY))


# ----------------------------------------------------------------------
# Loops de menu
# ----------------------------------------------------------------------
def pool(rank, level):
    return [n for n, i in REGISTRY.items() if i["rank"] == rank and (level is None or i["level"] == level)]


def exam_loop(rank, level):
    names = pool(rank, level)
    if not names:
        print("Pool vazio.")
        return
    current = random.choice(names)
    d, solfile, dest = prepare(current)
    show_subject(d, current, dest)

    while True:
        try:
            cmd = input(color("/> ", C.MAGENTA, C.BOLD)).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if cmd == "test":
            ok, msg = grade(current)
            print()
            if ok:
                print(color("  ✔  PASSED 🎉  (%s)" % msg, C.GREEN, C.BOLD))
                print(color("  Digite 'next' para outro exercício.", C.GREY))
            else:
                print(color("  ✗  FAIL", C.RED, C.BOLD))
                print(msg)
            print()
        elif cmd == "next":
            current = random.choice(names)
            d, solfile, dest = prepare(current)
            show_subject(d, current, dest)
        elif cmd == "subject":
            show_subject(d, current, dest)
        elif cmd == "reset":
            (RENDU / current / solfile).write_text((d / solfile).read_text())
            print(color("  Template restaurado.", C.YELLOW))
        elif cmd == "menu":
            return
        elif cmd in ("exit", "quit"):
            sys.exit(0)
        else:
            print(color("  Comandos: test | next | subject | reset | menu | exit", C.GREY))


def menu():
    while True:
        print("\033[2J\033[H", end="")
        print(color("=" * 70, C.CYAN))
        print(color("        🐍  py_examshell — treino dos exames da 42 em Python", C.CYAN, C.BOLD))
        print(color("=" * 70, C.CYAN))
        print()
        print("  " + color("1.", C.BOLD) + " Exam Rank 02 — Nível 1  (strings básicas)")
        print("  " + color("2.", C.BOLD) + " Exam Rank 02 — Nível 2  (atoi, do_op, bits…)")
        print("  " + color("3.", C.BOLD) + " Exam Rank 02 — Nível 3  (bases, pgcd, hex…)")
        print("  " + color("4.", C.BOLD) + " Exam Rank 02 — Nível 4  (split, sort, fprime…)")
        print("  " + color("5.", C.BOLD) + " Exam Rank 03           (backtracking, parsing)")
        print("  " + color("6.", C.BOLD) + " Exam Rank 04 — Nível 1  (processos, pipes, sinais)")
        print("  " + color("7.", C.BOLD) + " Exam Rank 04 — Nível 2  (argo/JSON, vbc)")
        print("  " + color("8.", C.BOLD) + " Exam Rank 05 — Nível 1  (classes: vect2, bigint, polyset)")
        print("  " + color("9.", C.BOLD) + " Exam Rank 05 — Nível 2  (bsq, life)")
        print("  " + color("0.", C.BOLD) + " Exam Rank 06           (mini_db, mini_serv — sockets)")
        print()
        print("  " + color("q.", C.BOLD) + " Sair")
        print()
        try:
            choice = input(color("Escolha: ", C.MAGENTA, C.BOLD)).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        routes = {
            "1": ("rank02", "1"), "2": ("rank02", "2"), "3": ("rank02", "3"),
            "4": ("rank02", "4"), "5": ("rank03", None),
            "6": ("rank04", "1"), "7": ("rank04", "2"),
            "8": ("rank05", "1"), "9": ("rank05", "2"),
            "0": ("rank06", None),
        }
        if choice in routes:
            exam_loop(*routes[choice])
        elif choice in ("q", "quit", "exit"):
            return


# ----------------------------------------------------------------------
# Entrada
# ----------------------------------------------------------------------
def main():
    args = sys.argv[1:]
    if not args:
        menu()
        return
    if args[0] == "grade" and len(args) >= 2:
        ok, msg = grade(args[1])
        print(color("PASSED 🎉", C.GREEN, C.BOLD) if ok else color("FAIL", C.RED, C.BOLD))
        print(msg)
        sys.exit(0 if ok else 1)
    if args[0] == "rank02":
        lvl = args[1] if len(args) > 1 else "1"
        exam_loop("rank02", lvl)
        return
    if args[0] == "rank03":
        exam_loop("rank03", None)
        return
    if args[0] in ("rank04", "rank05"):
        lvl = args[1] if len(args) > 1 else "1"
        exam_loop(args[0], lvl)
        return
    if args[0] == "rank06":
        exam_loop("rank06", None)
        return
    print(__doc__)


if __name__ == "__main__":
    main()
