"""Small deterministic input families for the standalone solution checks."""
import itertools
from collections import Counter
from functools import lru_cache

SIGNED = (-1, 0, 1)


def arrays(letters=SIGNED, stop=5, start=0):
    for n in range(start, stop + 1):
        for a in itertools.product(letters, repeat=n):
            yield (list(a),)


def words(letters="ab", stop=5, start=0):
    return ("".join(a) for a, in arrays(letters, stop, start))


def subsets(items):
    for n in range(len(items) + 1):
        yield from itertools.combinations(items, n)


def matrices(shapes=((1, 1), (2, 2), (2, 3)), alphabet=SIGNED):
    for m, n in shapes:
        for cells in itertools.product(alphabet, repeat=m*n):
            yield ([list(cells[i:i + n]) for i in range(0, len(cells), n)],)


def rotate(a, k):
    if not a:
        return []
    j = k % len(a)
    return a[-j:] + a[:-j]


def spans(a):
    return (a[i:j] for i in range(len(a)) for j in range(i + 1, len(a) + 1))


def pairs(items):
    return itertools.combinations(items, 2)


def operations(actions, length, *, minimum=0):
    for n in range(minimum, length + 1):
        yield from itertools.product(actions, repeat=n)


def stack_sequences(pushes, reads, pops, other, limit, capacity=None):
    """Operation lists without an invalid pop or read."""
    def generate(items, depth, n):
        yield items
        if n:
            if capacity is None or depth < capacity:
                for step in pushes:
                    yield from generate(items + list(step), depth + 1, n - 1)
            if depth:
                for step in pops:
                    yield from generate(items + list(step), depth - 1, n - 1)
            for step in (*other, *(reads if depth else ())):
                yield from generate(items + list(step), depth, n - 1)
    yield from generate([], 0, limit)


class Node:
    """Use identity for links, including distinct nodes with equal values."""
    def __init__(self, value=0):
        self.val = value
        self.next = self.random = self.left = self.right = None


def linked(values):
    first = None
    for x in reversed(values):
        node = Node(x)
        node.next, first = first, node
    return first


def nodes(head):
    out, seen = [], set()
    while head is not None:
        if id(head) in seen:
            raise ValueError("Unexpected cycle in result")
        seen.add(id(head))
        out.append(head)
        head = head.next
    return out


def values(head):
    return [node.val for node in nodes(head)]


@lru_cache(None)
def shapes(n):
    """All ordered binary tree shapes with n vertices."""
    if not n:
        return (None,)
    return tuple((left, right) for i in range(n)
                 for left in shapes(i) for right in shapes(n - 1 - i))


def build(shape, seq):
    if shape is None:
        return None
    node = Node(next(seq))
    node.left = build(shape[0], seq)
    node.right = build(shape[1], seq)
    return node


def trees(stop=5, start=0, alphabet=None):
    for n in range(start, stop + 1):
        for shape in shapes(n):
            labels = (range(n),) if alphabet is None else itertools.product(alphabet, repeat=n)
            for seq in labels:
                yield build(shape, iter(seq))


def paths(root, key=""):
    if root is None:
        return {}
    return {key: root.val, **paths(root.left, key + "L"), **paths(root.right, key + "R")}


def traverse(root, order="NLR"):
    if root is not None:
        for part in order:
            if part == "N":
                yield root
            else:
                yield from traverse(root.left if part == "L" else root.right, order)


def search_trees(stop=6, start=0):
    for tree in trees(stop, start):
        for i, node in enumerate(traverse(tree, "LNR")):
            node.val = i - 2
        yield tree


def digraphs(stop=3, start=1, self_edges=True):
    for n in range(start, stop + 1):
        arcs = [[i, j] for i in range(n) for j in range(n) if i != j or self_edges]
        for edges in subsets(arcs):
            yield n, list(edges)


def valid_order(n, edges):
    return (order for order in itertools.permutations(range(n))
            if all(order.index(a) < order.index(b) for a, b in edges))


def shortest_jumps(a):
    distance = {0: 0}
    for i in range(len(a)):
        if i in distance:
            for j in range(i + 1, min(i + a[i] + 1, len(a))):
                distance.setdefault(j, distance[i] + 1)
    return distance.get(len(a) - 1, -1)


def powers_of_ten(a):
    return int("".join(map(str, a)) or "0")


def frequency(a):
    counts = Counter(a)
    return sorted(counts, key=lambda x: -counts[x])
