class bigint:
    def __init__(self, value=0):
        if isinstance(value, bigint):
            self.s = value.s
        else:
            self.s = self._strip(str(value))

    @staticmethod
    def _strip(s):
        s = s.lstrip("0")
        return s if s else "0"

    def _as(self, o):
        return o if isinstance(o, bigint) else bigint(o)

    def __add__(self, o):
        o = self._as(o)
        a, b = self.s, o.s
        i, j = len(a) - 1, len(b) - 1
        carry = 0
        out = []
        while i >= 0 or j >= 0 or carry:
            da = ord(a[i]) - 48 if i >= 0 else 0
            db = ord(b[j]) - 48 if j >= 0 else 0
            t = da + db + carry
            out.append(chr(48 + t % 10))
            carry = t // 10
            i -= 1
            j -= 1
        return bigint("".join(reversed(out)))

    def __lshift__(self, n):
        n = int(n.s) if isinstance(n, bigint) else int(n)
        if self.s == "0":
            return bigint(0)
        return bigint(self.s + "0" * n)

    def __rshift__(self, n):
        n = int(n.s) if isinstance(n, bigint) else int(n)
        r = self.s[:-n] if n < len(self.s) else ""
        return bigint(r if r else "0")

    def _cmp(self, o):
        o = self._as(o)
        if len(self.s) != len(o.s):
            return -1 if len(self.s) < len(o.s) else 1
        if self.s < o.s:
            return -1
        if self.s > o.s:
            return 1
        return 0

    def __lt__(self, o):
        return self._cmp(o) < 0

    def __le__(self, o):
        return self._cmp(o) <= 0

    def __gt__(self, o):
        return self._cmp(o) > 0

    def __ge__(self, o):
        return self._cmp(o) >= 0

    def __eq__(self, o):
        return self._cmp(o) == 0

    def __ne__(self, o):
        return self._cmp(o) != 0

    def __str__(self):
        return self.s

    __repr__ = __str__
