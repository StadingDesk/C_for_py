class vect2:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __getitem__(self, i):
        return self.x if i == 0 else self.y

    def __setitem__(self, i, v):
        if i == 0:
            self.x = v
        else:
            self.y = v

    def __add__(self, o):
        return vect2(self.x + o.x, self.y + o.y)

    def __sub__(self, o):
        return vect2(self.x - o.x, self.y - o.y)

    def __mul__(self, k):
        return vect2(self.x * k, self.y * k)

    def __rmul__(self, k):
        return vect2(self.x * k, self.y * k)

    def __neg__(self):
        return vect2(-self.x, -self.y)

    def __eq__(self, o):
        return self.x == o.x and self.y == o.y

    def __ne__(self, o):
        return not self.__eq__(o)

    def __repr__(self):
        return "{%s, %s}" % (self.x, self.y)

    __str__ = __repr__
