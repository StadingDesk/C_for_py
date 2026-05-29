"""Moulinette do Nível 3. Roda o SEU código contra o gabarito."""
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
g_base = _load(GAB / "ft_atoi_base.py", "g_base")
s_base = _load(BASE / "32_ft_atoi_base" / "ft_atoi_base.py", "s_base")
g_range = _load(GAB / "ft_range.py", "g_range")
s_range = _load(BASE / "33_ft_range" / "ft_range.py", "s_range")
g_rrange = _load(GAB / "ft_rrange.py", "g_rrange")
s_rrange = _load(BASE / "34_ft_rrange" / "ft_rrange.py", "s_rrange")

# ---- programas (gerar esperado) ----
g_epur = _load(GAB / "epur_str.py", "g_epur")
g_exp = _load(GAB / "expand_str.py", "g_exp")
g_pgcd = _load(GAB / "pgcd.py", "g_pgcd")
g_lcm = _load(GAB / "lcm.py", "g_lcm")
g_hex = _load(GAB / "print_hex.py", "g_hex")
g_cap = _load(GAB / "str_capitalizer.py", "g_cap")
g_tab = _load(GAB / "tab_mult.py", "g_tab")


@pytest.mark.parametrize("s,base", [
    ("ff", 16), ("101", 2), ("-7", 8), ("1g", 16), ("  +2a", 16), ("777", 8), ("0", 10),
])
def test_ft_atoi_base(s, base):
    assert s_base.ft_atoi_base(s, base) == g_base.ft_atoi_base(s, base)


@pytest.mark.parametrize("a,b", [(1, 3), (3, 1), (5, 5), (-2, 2), (0, 0)])
def test_ft_range(a, b):
    assert s_range.ft_range(a, b) == g_range.ft_range(a, b)


@pytest.mark.parametrize("a,b", [(1, 3), (3, 1), (5, 5), (-2, 2)])
def test_ft_rrange(a, b):
    assert s_rrange.ft_rrange(a, b) == g_rrange.ft_rrange(a, b)


@pytest.mark.parametrize("arg", ["   Batman and    Robin    ", "  ", "solo", "a b c"])
def test_epur_str(arg):
    assert run("30_epur_str", "epur_str.py", arg) == g_epur.epur_str(arg) + "\n"


@pytest.mark.parametrize("arg", ["Batman and   Robin", "   ", "x"])
def test_expand_str(arg):
    assert run("31_expand_str", "expand_str.py", arg) == g_exp.expand_str(arg) + "\n"


@pytest.mark.parametrize("a,b", [("42", "12"), ("17", "5"), ("100", "0"), ("48", "36")])
def test_pgcd(a, b):
    assert run("35_pgcd", "pgcd.py", a, b) == str(g_pgcd.pgcd(int(a), int(b))) + "\n"


def test_pgcd_argc():
    assert run("35_pgcd", "pgcd.py", "42") == "\n"


@pytest.mark.parametrize("a,b", [("4", "6"), ("7", "5"), ("9", "0"), ("12", "18")])
def test_lcm(a, b):
    assert run("36_lcm", "lcm.py", a, b) == str(g_lcm.lcm(int(a), int(b))) + "\n"


@pytest.mark.parametrize("n", ["42", "255", "0", "16", "4096"])
def test_print_hex(n):
    assert run("37_print_hex", "print_hex.py", n) == g_hex.to_hex(int(n)) + "\n"


def test_print_hex_argc():
    assert run("37_print_hex", "print_hex.py") == "\n"


@pytest.mark.parametrize("args", [
    ["hello WORLD"], ["first", "second sentence HERE"], ["1ab2 cd"], ["a-b c"],
])
def test_str_capitalizer(args):
    expected = "".join(g_cap.capitalize(a) + "\n" for a in args)
    assert run("38_str_capitalizer", "str_capitalizer.py", *args) == expected


def test_str_capitalizer_noargs():
    assert run("38_str_capitalizer", "str_capitalizer.py") == "\n"


@pytest.mark.parametrize("n", ["9", "1", "0", "7"])
def test_tab_mult(n):
    assert run("39_tab_mult", "tab_mult.py", n) == g_tab.tab_mult(int(n)) + "\n"
