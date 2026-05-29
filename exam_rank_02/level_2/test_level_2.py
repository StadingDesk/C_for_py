"""Moulinette do Nível 2. Roda o SEU código contra o gabarito."""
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
    res = subprocess.run(
        [sys.executable, str(BASE / folder / file), *args],
        capture_output=True, text=True,
    )
    return res.stdout


# ---- funções puras ----
g_atoi = _load(GAB / "ft_atoi.py", "g_atoi")
s_atoi = _load(BASE / "20_ft_atoi" / "ft_atoi.py", "s_atoi")
g_cmp = _load(GAB / "ft_strcmp.py", "g_cmp")
s_cmp = _load(BASE / "21_ft_strcmp" / "ft_strcmp.py", "s_cmp")
g_rev = _load(GAB / "ft_strrev.py", "g_rev")
s_rev = _load(BASE / "22_ft_strrev" / "ft_strrev.py", "s_rev")
g_max = _load(GAB / "ft_max.py", "g_max")
s_max = _load(BASE / "26_max" / "ft_max.py", "s_max")
g_pow = _load(GAB / "is_power_of_2.py", "g_pow")
s_pow = _load(BASE / "29_is_power_of_2" / "is_power_of_2.py", "s_pow")

# ---- programas (para gerar o esperado) ----
g_doop = _load(GAB / "do_op.py", "g_doop")
g_last = _load(GAB / "last_word.py", "g_last")
g_wd = _load(GAB / "wdmatch.py", "g_wd")
g_inter = _load(GAB / "inter.py", "g_inter")
g_union = _load(GAB / "union.py", "g_union")


@pytest.mark.parametrize("s", ["42", "   -42abc", "+7", "abc", "  0042", "-0", "", "  12 34"])
def test_ft_atoi(s):
    assert s_atoi.ft_atoi(s) == g_atoi.ft_atoi(s)


@pytest.mark.parametrize("a,b", [
    ("abc", "abc"), ("abc", "abd"), ("abc", "ab"), ("", ""), ("ab", "abc"), ("z", "a"),
])
def test_ft_strcmp(a, b):
    assert s_cmp.ft_strcmp(a, b) == g_cmp.ft_strcmp(a, b)


@pytest.mark.parametrize("s", ["abc", "", "42!", "racecar"])
def test_ft_strrev(s):
    assert s_rev.ft_strrev(s) == g_rev.ft_strrev(s)


@pytest.mark.parametrize("tab", [[1, 5, 3], [-4, -2, -9], [], [7], [0, 0, 0]])
def test_ft_max(tab):
    assert s_max.ft_max(tab) == g_max.ft_max(tab)


@pytest.mark.parametrize("n", [1, 2, 4, 8, 16, 1024, 0, -2, 12, 3, 6])
def test_is_power_of_2(n):
    assert s_pow.is_power_of_2(n) == g_pow.is_power_of_2(n)


@pytest.mark.parametrize("a,op,b", [
    ("1", "+", "1"), ("42", "/", "0"), ("5", "%", "0"), ("1", "p", "1"),
    ("-7", "/", "2"), ("-7", "%", "2"), ("10", "*", "3"), ("9", "-", "20"),
])
def test_do_op(a, op, b):
    expected = g_doop.do_op(int(a), op, int(b)) + "\n"
    assert run("23_do_op", "do_op.py", a, op, b) == expected


def test_do_op_argc():
    assert run("23_do_op", "do_op.py", "1", "+") == "\n"


@pytest.mark.parametrize("arg", ["this is sparta", "  lorem,ipsum   ", "  ", "single"])
def test_last_word(arg):
    assert run("24_last_word", "last_word.py", arg) == g_last.last_word(arg) + "\n"


def test_last_word_argc():
    assert run("24_last_word", "last_word.py") == "\n"


@pytest.mark.parametrize("s1,s2", [
    ("faya", "fgvvfdxcacpolfk"),
    ("quaranta", "qfqfsudpaykdoesomewthing dvtbxquaranta"),
    ("error", "anything"),
    ("abc", "aXbXc"),
])
def test_wdmatch(s1, s2):
    assert run("25_wdmatch", "wdmatch.py", s1, s2) == g_wd.wdmatch(s1, s2) + "\n"


def test_wdmatch_argc():
    assert run("25_wdmatch", "wdmatch.py", "a") == "\n"


@pytest.mark.parametrize("s1,s2", [
    ("padinton", "paris"), ("ddf6vewg64f", "gtwthgdwthdwftemf"), ("rien", ""),
])
def test_inter(s1, s2):
    assert run("27_inter", "inter.py", s1, s2) == g_inter.inter(s1, s2) + "\n"


@pytest.mark.parametrize("s1,s2", [
    ("zpadinton", "paris"), ("ddf6vewg64f", "gtwthgdwthdwftemf"), ("rien", ""),
])
def test_union(s1, s2):
    assert run("28_union", "union.py", s1, s2) == g_union.union(s1, s2) + "\n"
