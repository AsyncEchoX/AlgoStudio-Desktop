"""Additional checks for CodeTop 451 through 500."""
from collections import Counter
from functools import lru_cache
import itertools as it
import math
import statistics
from os.path import commonprefix

from .support import arrays, linked, matrices, operations, paths, subsets, traverse, trees, values, words
from .ranks_401_450 import islands


def paint(a):
    return min(sum(row[i] for row, i in zip(a, order)) for order in it.product(range(3), repeat=len(a))
               if all(i != j for i, j in it.pairwise(order)))


def distance(a):
    n = len(a)
    unseen = {(i, j) for i, j in it.product(range(n), repeat=2) if a[i][j] == 0}
    if (0, 0) not in unseen:
        return -1
    frontier = {(0, 0)}
    for steps in range(1, n*n + 1):
        if (n - 1, n - 1) in frontier:
            return steps
        unseen -= frontier
        frontier = {(i, j) for i, j in unseen if any(max(abs(i - r), abs(j - c)) <= 1 for r, c in frontier)}
    return -1


def letters(a):
    counts = Counter(a[0])
    for s in a[1:]:
        counts &= Counter(s)
    return sorted(counts.elements())


def options(s):
    balanced = set()
    slots = [i for i, c in enumerate(s) if c in "()"]
    for subset in subsets(slots):
        t = "".join(v for i, v in enumerate(s) if i not in subset)
        if balanced and len(t) < len(next(iter(balanced))):
            break
        depth = list(it.accumulate((c == "(") - (c == ")") for c in t))
        if not depth or (depth[-1] == 0 and min(depth) >= 0):
            balanced.add(t)
    return balanced


def closed(a):
    return sum(all(0 < i < len(a) - 1 and 0 < j < len(a[0]) - 1 for i, j in part) for part in islands(a, 0))


def fares(days, costs):
    @lru_cache(None)
    def best(i):
        if i == len(days):
            return 0
        return min(c + best(sum(x < days[i] + width for x in days)) for width, c in zip((1, 7, 30), costs))
    return best(0)


def perimeter(a):
    edges = set()
    for i, row in enumerate(a):
        for j, x in enumerate(row):
            if x:
                edges ^= {("v", i, j), ("h", i, j), ("v", i, j + 1), ("h", i + 1, j)}
    return len(edges)


def equal_path(t):
    p = paths(t)
    best = 0
    for a, b in it.combinations(p, 2):
        k = len(commonprefix((a, b)))
        chain = [p[u[:j]] for u in (a, b) for j in range(k, len(u) + 1)]
        if len(set(chain)) == 1:
            best = max(best, len(chain) - 2)
    return best


def cover(a):
    _, l, r = min((max(q) - min(q), min(q), max(q)) for q in it.product(*a))
    return [l, r]


def prune(t):
    p = paths(t)
    return {s:n for s, n in p.items() if any(k.startswith(s) and v for k, v in p.items())}


def ratios():
    for scale in it.product((1., 2., 5.), repeat=4):
        vals = dict(zip("abcd", scale))
        for edges in ("abbc", "abcd", "abbccd", "abbcac"):
            queries = "aabacaddaccbbddaee"
            pairs = list(zip(edges[::2], edges[1::2]))
            answers = []
            for a, b in zip(queries[::2], queries[1::2]):
                reach = {a}
                for _ in pairs:
                    reach |= {c for x, y in pairs if x in reach or y in reach for c in (x, y)}
                answers.append(vals[a]/vals[b] if a in edges and b in reach else -1.)
            yield list(edges), [vals[x]/vals[y] for x, y in pairs], list(queries), answers


def cases(check):
    check(452, arrays(range(3), 6), "maxProfit",
          lambda a:max([0] + [b - x for x, b in it.combinations(a, 2)]))
    check(453, ((a, k) for a, in arrays((1, 2, 3), 5, 1) for k in range(len(a) + 1)), "maxScore",
          lambda a, k:max(sum(a[:i]) + sum(a[len(a) - k + i:]) for i in range(k + 1)))
    check(454, it.chain([([],)], matrices(((1, 3), (2, 3), (3, 3)), (1, 3))), "minCost", paint)
    check(455, ((t,) for t in trees(4, 1, (0, 23, 10**6))), "maximumAverageSubtree",
          lambda t:max(statistics.mean(paths(n).values()) for n in traverse(t)),
          equivalent=lambda a, b:math.isclose(a, b, rel_tol=1e-12))
    check(456, arrays(range(4)), "hIndex",
          lambda a:max(h for h in range(len(a) + 1) if sum(x >= h for x in a) >= h))
    check(458, matrices(((1, 1), (2, 2), (3, 3)), (0, 1)), "shortestPathBinaryMatrix", distance)
    check(459, arrays(("a", "ab", "aab", "bba", "c"), 4, 1), "commonChars", letters, normalize=sorted)
    ugly = {2**i*3**j*5**k for i, j, k in it.product(range(11), repeat=3)}
    check(460, ((i,) for i in range(-50, 1025)), "isUgly", lambda n:n in ugly)
    check(461, ((s,) for s in words("()a", 6)), "minRemoveToMakeValid", options, equivalent=lambda a, b:b in a)
    grids = ((1, 1), (2, 3), (3, 3))
    check(462, matrices(grids, (0, 1)), "closedIsland", closed)
    check(463, arrays(), "subsetsWithDup", lambda a:sorted(set(subsets(sorted(a)))),
          normalize=lambda r:sorted(map(tuple, r)))
    check(465, ((list(days), list(costs)) for days in subsets([1, 7, 8, 30, 31, 365])
                for costs in it.product((1, 4, 9), repeat=3)), "mincostTickets", fares)
    check(466, ((n,) for n in (*range(501), 99999, 10**48 - 1)), "plusOne", lambda n:list(map(int, str(n + 1))),
          arguments=lambda t:(linked(list(map(int, str(t[0])))),), normalize=values)
    check(468, matrices(grids, (0, 1)), "islandPerimeter", perimeter)
    check(469, ((t,) for t in trees(5, alphabet=(0, 1))), "longestUnivaluePath", equal_path)
    seq = [[-3], [-2, 0, 1], [0, 3], [1, 1], [5, 9], [2, 5, 8]]
    check(470, ((list(combo),) for combo in operations(seq, 4, minimum=1)), "smallestRange", cover)
    check(471, ((t,) for t in trees(5, alphabet=(0, 1))), "pruneTree", prune, normalize=paths)
    check(472, ratios(), "calcEquation", lambda a, b, c, ans:ans, arguments=lambda t:t[:3],
          equivalent=lambda a, b:len(a) == len(b) and all(math.isclose(i, j, rel_tol=1e-10) for i, j in zip(a, b)))
    squares = {i*i + j*j for i, j in it.product(range(65), repeat=2)}
    check(474, ((n,) for n in range(4097)), "judgeSquareSum", lambda n:n in squares)
