"""
Moulinette do Nível 1.

Roda o SEU código (nas subpastas) e compara com o gabarito.
Uso:
    pytest exam_rank_02/level_1/ -v
    pytest exam_rank_02/level_1/ -k first_word -v
"""
import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

BASE = Path(__file__).parent
GAB = BASE / "gabarito"


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(folder, file, *args):
    """Executa o script do aluno e devolve o stdout."""
    script = BASE / folder / file
    res = subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True, text=True,
    )
    return res.stdout


# ----------------------------------------------------------------------
# Exercícios em formato de PROGRAMA (argv -> stdout)
# ----------------------------------------------------------------------
g_first_word = _load(GAB / "first_word.py", "g_first_word")
g_repeat = _load(GAB / "repeat_alpha.py", "g_repeat")
g_rev = _load(GAB / "rev_print.py", "g_rev")
g_rot13 = _load(GAB / "rot_13.py", "g_rot13")
g_rotone = _load(GAB / "rotone.py", "g_rotone")
g_snr = _load(GAB / "search_and_replace.py", "g_snr")
g_ulstr = _load(GAB / "ulstr.py", "g_ulstr")
g_putstr = _load(GAB / "ft_putstr.py", "g_putstr")
g_fizz = _load(GAB / "fizzbuzz.py", "g_fizz")


@pytest.mark.parametrize("arg", [
    "FOR PONY", "this        ...is sparta", "   ", "lorem", "a\tb c", "",
])
def test_first_word(arg):
    assert run("00_first_word", "first_word.py", arg) == g_first_word.first_word(arg) + "\n"


def test_first_word_argc():
    assert run("00_first_word", "first_word.py") == "\n"
    assert run("00_first_word", "first_word.py", "a", "b") == "\n"


def test_fizzbuzz():
    assert run("01_fizzbuzz", "fizzbuzz.py") == g_fizz.fizzbuzz() + "\n"


@pytest.mark.parametrize("arg", ["abc", "Hello World!", "", "z Z a A", "42!"])
def test_repeat_alpha(arg):
    assert run("05_repeat_alpha", "repeat_alpha.py", arg) == g_repeat.repeat_alpha(arg) + "\n"


def test_repeat_alpha_argc():
    assert run("05_repeat_alpha", "repeat_alpha.py") == "\n"


@pytest.mark.parametrize("arg", ["zaz", "Hello world", "", "abc123"])
def test_rev_print(arg):
    assert run("06_rev_print", "rev_print.py", arg) == g_rev.rev_print(arg) + "\n"


def test_rev_print_argc():
    assert run("06_rev_print", "rev_print.py") == "\n"


@pytest.mark.parametrize("arg", ["abc", "My horse is Amazing.", "nN", "123!", ""])
def test_rot_13(arg):
    assert run("07_rot_13", "rot_13.py", arg) == g_rot13.rot_13(arg) + "\n"


def test_rot_13_argc():
    assert run("07_rot_13", "rot_13.py", "a", "b") == "\n"


@pytest.mark.parametrize("arg", ["abc", "zzZ", "My horse.", "123!", ""])
def test_rotone(arg):
    assert run("08_rotone", "rotone.py", arg) == g_rotone.rotone(arg) + "\n"


def test_rotone_argc():
    assert run("08_rotone", "rotone.py") == "\n"


@pytest.mark.parametrize("s,c1,c2", [
    ("Hello world", "l", "z"),
    ("abcabc", "a", "X"),
    ("no match", "Z", "Q"),
])
def test_search_and_replace(s, c1, c2):
    assert run("09_search_and_replace", "search_and_replace.py", s, c1, c2) == \
        g_snr.search_and_replace(s, c1, c2) + "\n"


def test_search_and_replace_argc():
    snr = ("09_search_and_replace", "search_and_replace.py")
    assert run(*snr, "Hello world", "lo", "z") == "\n"   # c1 com 2 chars
    assert run(*snr, "Hello world") == "\n"               # argc errado
    assert run(*snr) == "\n"


@pytest.mark.parametrize("arg", ["Hello World!", "ABC abc 123", "", "MiXeD"])
def test_ulstr(arg):
    assert run("10_ulstr", "ulstr.py", arg) == g_ulstr.ulstr(arg) + "\n"


def test_ulstr_argc():
    assert run("10_ulstr", "ulstr.py") == "\n"


def test_putstr():
    assert run("04_ft_putstr", "ft_putstr.py", "Hello world") == g_putstr.putstr("Hello world")
    assert run("04_ft_putstr", "ft_putstr.py", "") == ""


def test_putstr_argc():
    assert run("04_ft_putstr", "ft_putstr.py") == ""
    assert run("04_ft_putstr", "ft_putstr.py", "a", "b") == ""


# ----------------------------------------------------------------------
# Exercícios em formato de FUNÇÃO (import direto)
# ----------------------------------------------------------------------
g_strlen = _load(GAB / "ft_strlen.py", "g_strlen")
s_strlen = _load(BASE / "02_ft_strlen" / "ft_strlen.py", "s_strlen")
g_swap = _load(GAB / "ft_swap.py", "g_swap")
s_swap = _load(BASE / "03_ft_swap" / "ft_swap.py", "s_swap")
g_strcpy = _load(GAB / "ft_strcpy.py", "g_strcpy")
s_strcpy = _load(BASE / "11_ft_strcpy" / "ft_strcpy.py", "s_strcpy")


@pytest.mark.parametrize("s", ["", "42", "hello!", "a b\tc", "x" * 100])
def test_ft_strlen(s):
    assert s_strlen.ft_strlen(s) == g_strlen.ft_strlen(s)


@pytest.mark.parametrize("a,b", [(1, 2), ("x", "y"), (0, 0), (-5, 5)])
def test_ft_swap(a, b):
    assert s_swap.ft_swap(a, b) == g_swap.ft_swap(a, b)


@pytest.mark.parametrize("s", ["", "42born", "a b\tc", "long string here"])
def test_ft_strcpy(s):
    assert s_strcpy.ft_strcpy(s) == g_strcpy.ft_strcpy(s)
