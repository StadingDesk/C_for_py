"""Moulinette do Nível 4. Roda o SEU código contra o gabarito."""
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
g_split = _load(GAB / "ft_split.py", "g_split")
s_split = _load(BASE / "40_ft_split" / "ft_split.py", "s_split")
g_itoa = _load(GAB / "ft_itoa.py", "g_itoa")
s_itoa = _load(BASE / "41_ft_itoa" / "ft_itoa.py", "s_itoa")
g_sort = _load(GAB / "sort_int_tab.py", "g_sort")
s_sort = _load(BASE / "42_sort_int_tab" / "sort_int_tab.py", "s_sort")
g_flood = _load(GAB / "flood_fill.py", "g_flood")
s_flood = _load(BASE / "46_flood_fill" / "flood_fill.py", "s_flood")

# ---- programas ----
g_revw = _load(GAB / "rev_wstr.py", "g_revw")
g_ros = _load(GAB / "rostring.py", "g_ros")
g_fp = _load(GAB / "fprime.py", "g_fp")


@pytest.mark.parametrize("s", ["hello world", "  a\tb\nc  ", "", "   ", "one"])
def test_ft_split(s):
    assert s_split.ft_split(s) == g_split.ft_split(s)


@pytest.mark.parametrize("n", [42, -123, 0, 7, -1, 1000000])
def test_ft_itoa(n):
    assert s_itoa.ft_itoa(n) == g_itoa.ft_itoa(n)


@pytest.mark.parametrize("tab", [[3, 1, 2], [5, -1, 0, -9, 4], [], [1], [2, 2, 1]])
def test_sort_int_tab(tab):
    assert s_sort.sort_int_tab(list(tab)) == g_sort.sort_int_tab(list(tab))


GRID = ["wwwww", "wwwww", "wwwww", "wcccw", "wwwww"]
GRID2 = ["ccc", "cwc", "ccc"]


@pytest.mark.parametrize("grid,begin", [
    (GRID, (1, 3)),
    (GRID2, (0, 0)),
    (["ab", "cd"], (0, 0)),
])
def test_flood_fill(grid, begin):
    assert s_flood.flood_fill(grid, begin) == g_flood.flood_fill(grid, begin)


@pytest.mark.parametrize("arg", ["you are kind", "  Hello   World  ", "solo"])
def test_rev_wstr(arg):
    assert run("43_rev_wstr", "rev_wstr.py", arg) == g_revw.rev_wstr(arg) + "\n"


def test_rev_wstr_argc():
    assert run("43_rev_wstr", "rev_wstr.py") == "\n"


@pytest.mark.parametrize("arg", ["Hello you how are you", "  abc   def ghi ", "single"])
def test_rostring(arg):
    assert run("44_rostring", "rostring.py", arg) == g_ros.rostring(arg) + "\n"


def test_rostring_empty():
    assert run("44_rostring", "rostring.py", "   ") == "\n"


@pytest.mark.parametrize("n", ["42", "8", "13", "1", "100", "97"])
def test_fprime(n):
    assert run("45_fprime", "fprime.py", n) == g_fp.fprime(int(n)) + "\n"


def test_fprime_argc():
    assert run("45_fprime", "fprime.py") == "\n"
