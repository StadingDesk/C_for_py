# ----- classes-base fornecidas (NÃO precisa alterar) -----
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


# ----- VOCÊ implementa daqui pra baixo -----
class searchable_array_bag(array_bag):
    def has(self, x):
        # TODO
        pass


class searchable_tree_bag(tree_bag):
    def has(self, x):
        # TODO
        pass


class set:
    def __init__(self, bag):
        # TODO: guarde o bag
        pass

    # TODO: add(x) -> bool, has(x) -> bool, size() -> int


def main():
    for maker, label in [(searchable_array_bag, "array"), (searchable_tree_bag, "tree")]:
        s = set(maker())
        print(label, "add 5:", s.add(5))
        print(label, "add 3:", s.add(3))
        print(label, "add 5 again:", s.add(5))
        print(label, "size:", s.size())
        print(label, "has 3:", s.has(3))
        print(label, "has 9:", s.has(9))


if __name__ == "__main__":
    main()
