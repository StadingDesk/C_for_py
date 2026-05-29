class _Parser:
    def __init__(self, s):
        self.s = s
        self.i = 0

    def _cur(self):
        return self.s[self.i] if self.i < len(self.s) else None

    def _err(self):
        c = self._cur()
        if c is None:
            raise ValueError("Unexpected end of input")
        raise ValueError("Unexpected token '%s'" % c)

    def parse_value(self):
        c = self._cur()
        if c is None:
            raise ValueError("Unexpected end of input")
        if c == '"':
            return ("str", self.parse_string())
        if c == "{":
            return ("map", self.parse_map())
        if c == "-" or c.isdigit():
            return ("int", self.parse_int())
        self._err()

    def parse_int(self):
        start = self.i
        if self._cur() == "-":
            self.i += 1
        if self._cur() is None or not self._cur().isdigit():
            self._err()
        while self._cur() is not None and self._cur().isdigit():
            self.i += 1
        return int(self.s[start:self.i])

    def parse_string(self):
        self.i += 1  # abre aspas
        out = []
        while True:
            c = self._cur()
            if c is None:
                raise ValueError("Unexpected end of input")
            if c == '"':
                self.i += 1
                return "".join(out)
            if c == "\\":
                self.i += 1
                e = self._cur()
                if e is None:
                    raise ValueError("Unexpected end of input")
                if e in ('"', "\\"):
                    out.append(e)
                    self.i += 1
                else:
                    raise ValueError("Unexpected token '%s'" % e)
            else:
                out.append(c)
                self.i += 1

    def parse_map(self):
        self.i += 1  # {
        items = []
        if self._cur() == "}":
            self.i += 1
            return items
        while True:
            if self._cur() != '"':
                self._err()
            key = self.parse_string()
            if self._cur() != ":":
                self._err()
            self.i += 1
            val = self.parse_value()
            items.append((key, val))
            c = self._cur()
            if c == ",":
                self.i += 1
                continue
            if c == "}":
                self.i += 1
                return items
            self._err()


def _esc(s):
    out = []
    for c in s:
        if c in ('"', "\\"):
            out.append("\\")
        out.append(c)
    return "".join(out)


def _serialize(v):
    kind, val = v
    if kind == "int":
        return str(val)
    if kind == "str":
        return '"' + _esc(val) + '"'
    parts = ['"' + _esc(k) + '":' + _serialize(vv) for k, vv in val]
    return "{" + ",".join(parts) + "}"


def argo(s):
    return _serialize(_Parser(s).parse_value())
