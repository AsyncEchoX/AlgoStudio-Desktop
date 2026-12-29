"""Independent checks for CodeTop 501 through 510."""
import itertools
import re

from .support import arrays, words


def deletion_sum(a):
    # Enumerate every interval and every legal deletion, including no deletion.
    return max(sum(a[i:j]) - (a[k] if k < j else 0)
               for i in range(len(a)) for j in range(i + 1, len(a) + 1)
               for k in range(i, j + 1) if j - i > 1 or k == j)


def array_cases(check):
    patterns = words(("a", "b", ".", "a*", "b*", ".*"), 3)
    check(503, itertools.product(words("ab", 4), patterns), "isMatch",
          lambda text, pattern: re.fullmatch(pattern, text) is not None)
    check(504, ((list(a),) for n in range(25) for a in itertools.combinations(range(n+1), n)),
          "missingNumber", lambda a: next(x for x in range(len(a) + 1) if x not in a))
    check(505, arrays((-1, 0, 1, 2), 6, 1), "majorityElement",
          lambda a: sorted(x for x in set(a) if 3 * a.count(x) > len(a)))
    check(506, arrays((-4, -1, 0, 3), 6, 1), "maximumSum", deletion_sum)


def tree_cases(check):
    import itertools
    import random
    from types import SimpleNamespace

    def search_trees():
        for n in range(8):
            for order in itertools.permutations(range(n)):
                root = None
                for key in order:
                    node = SimpleNamespace(val=key * 1666, left=None, right=None)
                    if root is None:
                        root = node
                        continue
                    cur = root
                    while True:
                        side = "left" if key * 1666 < cur.val else "right"
                        if getattr(cur, side) is None:
                            setattr(cur, side, node)
                            break
                        cur = getattr(cur, side)
                yield (root,)

    def shape(root):
        return None if root is None else (root.val, shape(root.left), shape(root.right))

    def independent_copy(result, data):
        def identities(node):
            if node:
                yield id(node)
                yield from identities(node.left)
                yield from identities(node.right)
        assert set(identities(result)).isdisjoint(identities(data[0]))
        return shape(result)

    check(501, search_trees(), "roundTrip", shape, observe=independent_copy)

    def meetings():
        choices = [(i, j) for i in range(1, 5) for j in range(i, 5)]
        for n in range(6):
            for seq in itertools.combinations_with_replacement(choices, n):
                yield ([list(pair) for pair in reversed(seq)],)

    def best_schedule(events):
        masks = {0}
        for lo, hi in events:
            masks |= {m | (1 << day) for m in masks for day in range(lo, hi + 1)
                      if not m & (1 << day)}
        return max(m.bit_count() for m in masks)

    check(502, meetings(), "maxEvents", best_schedule)

    def rooted():
        rng = random.Random(509)
        for n in range(1, 17):
            for _ in range(60):
                order = rng.sample(range(n), n)
                edges = [[order[i], order[rng.randrange(i)]] for i in range(1, n)]
                rng.shuffle(edges)
                yield n, edges

    def all_heights(n, edges):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def height(u, prev=-1):
            return max((1 + height(v, u) for v in adj[u] if v != prev), default=0)

        heights = list(map(height, range(n)))
        return [i for i in range(n) if heights[i] == min(heights)]

    check(509, rooted(), "findMinHeightTrees", all_heights)


def graph_cases(check):
    import itertools
    import math
    import random

    def colored_graphs():
        rng = random.Random(507)
        for n in range(1, 9):
            for _ in range(80):
                yield (n, *([[rng.randrange(n), rng.randrange(n)]
                             for _ in range(rng.randrange(2*n + 1))] for _ in range(2)))

    def shortest(n, red, blue):
        # Matrix closure on the states (vertex, last edge colour).
        size = 2*n
        d = [[0 if i == j else size for j in range(size)] for i in range(size)]
        for color, edges in enumerate((red, blue)):
            for u, v in edges:
                d[2*u + 1 - color][2*v + color] = 1
        for k in range(size):
            for row in d:
                for j in range(size):
                    row[j] = min(row[j], row[k] + d[k][j])
        result = [min(d[s][2*i+c] for s in (0, 1) for c in (0, 1)) for i in range(n)]
        return [-1 if value == size else value for value in result]

    check(507, colored_graphs(), "shortestAlternatingPaths", shortest)
    check(508, ((list(a), k) for n in range(1, 6)
                for a in itertools.product((1, 2, 3, 1000), repeat=n)
                for k in (0, 1, 2, 6, 7, 1000, 1000000)),
          "numSubarrayProductLessThanK",
          lambda a, k: sum(math.prod(a[i:j]) < k for i in range(len(a)) for j in range(i+1, len(a)+1)))

    def scrambled():
        rng = random.Random(510)
        names = "zero one two three four five six seven eight nine".split()
        for n in range(1, 6):
            for digits in itertools.combinations_with_replacement(range(10), n):
                letters = list("".join(names[d] for d in digits))
                rng.shuffle(letters)
                yield "".join(letters), "".join(map(str, digits))

    check(510, scrambled(), "originalDigits", lambda letters, digits: digits,
          arguments=lambda t: t[:1])


def cases(check):
    tree_cases(check)
    array_cases(check)
    graph_cases(check)
