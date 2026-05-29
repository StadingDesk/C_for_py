import itertools
import math


def tsp(text):
    pts = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        parts = line.split(",")
        pts.append((float(parts[0]), float(parts[1])))
    n = len(pts)
    if n <= 1:
        return "0.00"

    def dist(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    best = None
    first = pts[0]
    for perm in itertools.permutations(pts[1:]):
        order = [first] + list(perm)
        total = 0.0
        for i in range(len(order)):
            total += dist(order[i], order[(i + 1) % len(order)])
        if best is None or total < best:
            best = total
    return "%.2f" % best
