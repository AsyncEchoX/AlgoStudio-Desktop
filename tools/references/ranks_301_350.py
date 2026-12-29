"""Additional checks for CodeTop 301 through 350."""
from fractions import Fraction
import itertools as it
import math
import string

from .support import (Node, SIGNED, arrays, operations, paths, search_trees, subsets,
                     traverse, trees, words)
from .ranks_101_150 import cache, copy_check, random_chain
from .ranks_151_200 import inorder
from .ranks_201_250 import puzzles
from .ranks_251_300 import levels, sequences


def justify(a, width):
    rows = []
    while a:
        count = max(i for i in range(1, len(a) + 1) if len(" ".join(a[:i])) <= width)
        line, a = a[:count], a[count:]
        if len(line) == 1 or not a:
            rows.append(" ".join(line).ljust(width))
            continue
        extra = width - len("".join(line))
        spaces = [""]*(count - 1)
        for j in range(extra):
            spaces[j%len(spaces)] += " "
        rows.append("".join(x + y for x, y in zip(line, spaces + [""])))
    return rows


def decimal(a, b):
    q = Fraction(a, b)
    prefix = ("-" if q < 0 else "") + str(int(abs(q)))
    if q.denominator == 1:
        return prefix
    # Split terminating and repeating digits by factoring the reduced denominator.
    d = q.denominator
    k = 0
    while (g := math.gcd(d, 10)) > 1:
        k += 1
        d //= g
    tail = abs(q)%1 * 10**k
    prefix += "." + (str(int(tail)).zfill(k) if k else "")
    if d == 1:
        return prefix
    period = next(j for j in range(1, d + 1) if pow(10, j, d) == 1)
    repeat = int(tail%1*(10**period - 1))
    return prefix + "(" + str(repeat).zfill(period) + ")"


def networks():
    for n in range(1, 6):
        for edges in subsets(list(it.combinations(range(n), 2))):
            yield ([[int(i == j or (min(i, j), max(i, j)) in edges) for j in range(n)] for i in range(n)],)


def count_groups(a):
    parts = [{i} for i in range(len(a))]
    for i, j in it.combinations(range(len(a)), 2):
        if a[i][j]:
            both = [p for p in parts if i in p or j in p]
            parts = [p for p in parts if p not in both] + [set.union(*both)]
    return len(parts)


def arrows(balloons):
    for selected in subsets(sorted(set(it.chain(*balloons)))):
        if all(any(a <= p <= b for p in selected) for a, b in balloons):
            return len(selected)


def ladder(start, end, words):
    times = {start:1}
    for _ in words:
        for s in words:
            costs = [k + 1 for t, k in times.items() if sum(x != y for x, y in zip(s, t)) == 1]
            if costs:
                times[s] = min([*costs, times.get(s, 10**6)])
    return times.get(end, 0)


def corrupted():
    for t in search_trees(5, 2):
        for a, b in it.combinations(traverse(t), 2):
            expected = paths(t)
            a.val, b.val = b.val, a.val
            yield t, expected
            a.val, b.val = b.val, a.val


def calculations():
    for a, b, c, d in it.product((0, 1, 5, 12), (0, 2, 9), (1, 3, 5), (2, 8)):
        yield f"{a} - {b} * {c} + {d}", a - b*c + d
        yield f"({a} - {b}) * {c}/{d}", math.trunc((a - b)*c/d)
        yield f"{a} - ({b} + {c}*{d})/{c}", a - math.trunc((b + c*d)/c)
        yield f"({a} + {b}) / ({c} + {d})", math.trunc((a + b)/(c + d))


def rectangles():
    sides = list(it.combinations(range(-2, 2), 2))
    for (x, u), (y, v) in it.product(sides, repeat=2):
        yield [x, y, u, v]


def area(rect):
    x, y, u, v = rect
    return set(it.product(range(x, u), range(y, v)))


def translate(num):
    s = str(num)
    return sum(all(len(s[i:j]) == 1 or (j == i + 2 and 10 <= int(s[i:j]) <= 25)
                   for i, j in it.pairwise((0, *cuts, len(s)))) for cuts in subsets(range(1, len(s))))


def next_links(root, data):
    if root is not data[0]:
        raise AssertionError("Expected original tree")
    level = [root] if root else []
    out = []
    while level:
        for node, other in zip(level, level[1:] + [None]):
            if node.next is not other:
                raise AssertionError("Bad next pointer")
        out.append([p.val for p in level])
        level = [c for p in level for c in (p.left, p.right) if c]
    return out


def connected():
    yield ([],)
    for a, in networks():
        if count_groups(a) == 1:
            yield ([[j + 1 for j, v in enumerate(row) if i != j and v] for i, row in enumerate(a)],)


def build_graph(t):
    a = t[0]
    items = [Node(i + 1) for i in range(len(a))]
    for row, item in zip(a, items):
        item.neighbors = [items[i - 1] for i in row]
    return (items[0] if items else None,)


def component(p):
    seen = {}
    todo = [p] if p else []
    while todo:
        q = todo.pop()
        if q.val not in seen:
            seen[q.val] = q
            todo.extend(q.neighbors)
        elif seen[q.val] is not q:
            raise AssertionError("Repeated vertex cloned twice")
    return seen


def cloned(result, data):
    first = component(data[0])
    second = component(result)
    if set(first.values()) & set(second.values()):
        raise AssertionError("Copy points into source graph")
    return [sorted(n.val for n in second[i].neighbors) for i in sorted(second)]


def intervals():
    for n in range(3):
        for s in it.combinations(range(6), 2*n):
            yield [list(s[i:i + 2]) for i in range(0, len(s), 2)]


def even_first(a):
    if sorted(a, key=lambda x:x%2) != a:
        raise AssertionError("Expected even values at the front")
    return sorted(a)


def valid_grid(board):
    blocks = [[board[i + a][j + b] for a, b in it.product(range(3), repeat=2)]
              for i, j in it.product((0, 3, 6), repeat=2)]
    return all(len(set(row) - {"."}) == sum(c != "." for c in row)
               for row in it.chain(board, zip(*board), blocks))


def grids():
    for board, _ in puzzles():
        yield (board,)
    for a, b in it.combinations(range(9), 2):
        for y in (0, 1, 4):
            grid = [["."]*9 for _ in range(9)]
            grid[0][a] = grid[y][b] = "7"
            yield (grid,)
            yield ([list(row) for row in zip(*grid)],)


def cases(check):
    check(302, (([1]*n, p) for n in range(5) for p in it.product(range(-1, n), repeat=n)),
          "copyRandomList", lambda a, p:tuple(zip(a, p)), arguments=random_chain, observe=copy_check)
    check(305, arrays((-3, -1, 0, 1, 2), 5, 3), "maximumProduct", lambda a:max(map(math.prod, it.combinations(a, 3))))
    check(306, ((a, w) for a, in arrays(("a", "cc", "xyz"), 5, 1) for w in range(3, 10)), "fullJustify", justify)
    check(307, it.product((-2**31, -31, -1, 0, 1, 3, 5, 17, 2**31 - 1), (*range(-20, 0), *range(1, 70), 333, 499, 500)),
          "fractionToDecimal", decimal)
    check(309, arrays((0, 2, 3, 10**9)), "maximumGap",
          lambda a:max((y - x for x, y in it.pairwise(sorted(a))), default=0))
    check(312, arrays(range(3), 6), "increasingTriplet",
          lambda a:any(x < y < z for x, y, z in it.combinations(a, 3)))
    check(313, ((i,) for i in (*range(0, 4000, 9), 10**6 - 1, 10**6, 10**9)), "thousandSeparator",
          lambda n:f"{n:,}".replace(",", "."))
    check(314, ((i,) for i in range(501)), "trailingZeroes",
          lambda n:len(str(math.factorial(n))) - len(str(math.factorial(n)).rstrip("0")))
    check(316, networks(), "findCircleNum", count_groups)
    check(317, it.product(words("ab中", 3), words("ab中", 3)), "strStr", str.find)
    check(318, sequences(), "validateStackSequences", lambda a, b, ok:ok, arguments=lambda t:t[:2])
    check(319, ((t,) for t in trees(6)), "buildTree", paths, normalize=paths,
          arguments=lambda t:(list(paths(t[0]).values()), inorder(t[0])))
    check(320, ((s,) for s in words("abc", 6)), "firstUniqChar",
          lambda s:next((c for c in s if s.count(c) == 1), " "))
    slots = list(it.combinations(range(5), 2))
    check(321, (([list(q) for q in a],) for a in operations(slots, 3)), "findMinArrowShots", arrows)
    ops = ([1, 1, 2], [1, 2, 3], [1, 3, 5], [1, 1, 4], [0, 1, 0], [0, 2, 0])
    check(322, ((c, list(seq)) for c in (1, 2) for seq in operations(ops, 4)), "apply",
          lambda c, a:cache(c, a, lfu=False))
    check(323, (("aaa", end, list(a)) for a in subsets(list(words("ab", 3, 3))) for end in ("aba", "bbb")),
          "ladderLength", ladder)
    check(325, corrupted(), "recoverTree", lambda root, expected:expected, arguments=lambda t:t[:1], normalize=paths)
    check(326, ((list(p),) for p in sorted(set(it.permutations([-2**31, 2, 2, 2, -1, -1, -1])))),
          "singleNumber", lambda a:next(x for x in a if a.count(x) == 1))
    check(328, calculations(), "calculate", lambda s, y:y, arguments=lambda t:t[:1])
    check(329, it.product(rectangles(), repeat=2), "isRectangleOverlap", lambda a, b:bool(area(a) & area(b)))
    check(331, ((list(a), k, x) for n in range(1, 7) for a in it.combinations_with_replacement(SIGNED, n)
                for k in range(1, n + 1) for x in (-3, 0, 1, 5)), "findClosestElements",
          lambda a, k, x:sorted(sorted(a, key=lambda v:(abs(v - x), v))[:k]))
    check(332, ((n,) for n in range(1, 1200)), "isHappy", happy)
    check(333, arrays(stop=6), "countSmaller", lambda a:[sum(y < x for y in a[i + 1:]) for i, x in enumerate(a)])
    check(334, ((s,) for s in words("abc", 6, 1)), "minInsertions",
          lambda s:len(s) - max(len(t) for t in subsets(s) if t == t[::-1]))
    check(336, it.product(words("019", 3, 1), repeat=2), "subtractStrings", lambda a, b:str(int(a) - int(b)))
    check(337, ((s,) for s in words("abc", 5, 1)), "permutation",
          lambda s:sorted({"".join(x) for x in it.permutations(s)}))
    check(338, ((n,) for n in range(0, 10001, 4)), "translateNum", translate)
    check(340, ((s,) for s in words("ABXYZ", 4, 1)), "titleToNumber",
          lambda s:sum((string.ascii_uppercase.index(c) + 1)*26**i for i, c in enumerate(s[::-1])))
    check(342, ((t,) for t in trees(6)), "connect", levels, observe=next_links)
    check(344, connected(), "cloneGraph", lambda a:a, arguments=build_graph, observe=cloned)
    check(345, it.product(intervals(), repeat=2), "intervalIntersection",
          lambda a, b:[[max(i, x), min(j, y)] for i, j in a for x, y in b if max(i, x) <= min(j, y)])
    check(346, ((n,) for n in range(1, 121)), "findContinuousSequence",
          lambda n:[list(range(i, j)) for i, j in it.combinations(range(1, n + 1), 2)
                    if j > i + 1 and (j - i)*(i + j - 1) == 2*n])
    check(347, arrays(range(4), 5, 1), "sortArrayByParity", sorted, normalize=even_first)
    check(348, grids(), "isValidSudoku", valid_grid)
    check(349, ((n,) for n in range(31)), "generate",
          lambda n:[[math.comb(i, j) for j in range(i + 1)] for i in range(n)])


def happy(n):
    seen = set()
    while n not in seen:
        seen.add(n)
        n = sum(int(x)**2 for x in str(n))
    return n == 1
