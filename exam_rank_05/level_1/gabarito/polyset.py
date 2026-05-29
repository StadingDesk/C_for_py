class array_bag:
    def __init__(self):
        self._items = []

    def add(self, x):
        self._items.append(x)

    def size(self):
        return len(self._items)

    def get(self, i):
        return self._items[i]


class tree_bag:
    class _Node:
        def __init__(self, v):
            self.v = v
            self.l = None
            self.r = None

    def __init__(self):
        self._root = None
        self._n = 0

    def add(self, x):
        self._n += 1
        if self._root is None:
            self._root = tree_bag._Node(x)
            return
        cur = self._root
        while True:
            if x < cur.v:
                if cur.l is None:
                    cur.l = tree_bag._Node(x)
                    return
                cur = cur.l
            else:
                if cur.r is None:
                    cur.r = tree_bag._Node(x)
                    return
                cur = cur.r

    def size(self):
        return self._n


class searchable_array_bag(array_bag):
    def has(self, x):
        for i in range(self.size()):
            if self.get(i) == x:
                return True
        return False


class searchable_tree_bag(tree_bag):
    def has(self, x):
        cur = self._root
        while cur is not None:
            if x == cur.v:
                return True
            cur = cur.l if x < cur.v else cur.r
        return False


class set:
    def __init__(self, bag):
        self._bag = bag

    def add(self, x):
        if self._bag.has(x):
            return False
        self._bag.add(x)
        return True

    def has(self, x):
        return self._bag.has(x)

    def size(self):
        return self._bag.size()
