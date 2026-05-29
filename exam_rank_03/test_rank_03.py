"""Moulinette do Exam Rank 03. Roda o SEU código contra o gabarito."""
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


g_perm = _load(GAB / "permutations.py", "g_perm")
g_rpn = _load(GAB / "rpn_calc.py", "g_rpn")
g_pset = _load(GAB / "powerset.py", "g_pset")
g_nq = _load(GAB / "n_queens.py", "g_nq")


def lines(items):
    return "".join(x + "\n" for x in items)


@pytest.mark.parametrize("arg", ["abc", "a", "ab", "dcba", "aab"])
def test_permutations(arg):
    assert run("00_permutations", "permutations.py", arg) == lines(g_perm.permutations(arg))


def test_permutations_argc():
    assert run("00_permutations", "permutations.py") == "\n"


@pytest.mark.parametrize("arg", [
    "3 4 +", "5 1 2 + 4 * + 3 -", "10 2 /", "7 3 -", "2 3 4 * *", "20 3 /",
])
def test_rpn_calc(arg):
    assert run("01_rpn_calc", "rpn_calc.py", arg) == str(g_rpn.rpn_calc(arg)) + "\n"


@pytest.mark.parametrize("args", [
    ["5", "1", "2", "3", "4", "5"],
    ["3", "1", "2", "3"],
    ["0", "1", "2"],
    ["10", "2", "4", "6", "8"],
])
def test_powerset(args):
    target = int(args[0])
    nums = [int(x) for x in args[1:]]
    expected = lines(g_pset.powerset(target, nums))
    assert run("03_powerset", "powerset.py", *args) == expected


@pytest.mark.parametrize("n", ["4", "1", "5", "6", "2", "8"])
def test_n_queens(n):
    assert run("04_n_queens", "n_queens.py", n) == lines(g_nq.n_queens(int(n)))


def test_n_queens_argc():
    assert run("04_n_queens", "n_queens.py") == "\n"
