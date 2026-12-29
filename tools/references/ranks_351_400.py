"""Additional checks for CodeTop 351 through 400."""
from collections import Counter
import itertools as it
import math

from .support import (Node, SIGNED, arrays, linked, matrices, operations, paths, search_trees,
                     spans, stack_sequences, traverse, trees, values, words)
from .ranks_101_150 import grids
from .ranks_201_250 import chinese, max_product
from .ranks_251_300 import pieces
from .ranks_301_350 import area, intervals, rectangles


def forests():
    yield (None,)
    for n in range(1, 8):
        for parents in it.product(*(range(i) for i in range(1, n))):
            items = [Node(i) for i in range(n)]
            for node in items:
                node.children = []
            for child, p in enumerate(parents, 1):
                items[p].children.append(items[child])
            yield (items[0],)


def levels(root):
    result = []
    def walk(t, d):
        if t is None:
            return
        if len(result) == d:
            result.append([])
        result[d].append(t.val)
        for c in t.children:
            walk(c, d + 1)
    walk(root, 0)
    return result


def left_or_both(t):
    if t is None:
        return None
    L, R = left_or_both(t.left), left_or_both(t.right)
    return t.val, L if L else R, R if L else None


def concatenations(s, a):
    candidates = {"".join(order) for order in it.permutations(a)}
    return [i for i in range(len(s)) if s[i:i + len(a)*len(a[0])] in candidates]


def sentences(s, items):
    options = sorted((p for p in pieces(s) if set(p) <= set(items)), key=lambda p:list(map(len, p)))
    return [" ".join(p) for p in options]


def count_submatrices(a, target):
    return sum(sum(sum(r[j:y]) for r in a[i:x]) == target for i, x in it.combinations(range(len(a) + 1), 2)
               for j, y in it.combinations(range(len(a[0]) + 1), 2))


def possible(s):
    return any(all(x != y for x, y in it.pairwise(p)) for p in it.permutations(s))


def rearranged(s, result):
    if not result:
        return not possible(s)
    return sorted(s) == sorted(result) and all(a != b for a, b in it.pairwise(result))


def dice(n):
    # Count bounded compositions by inclusion-exclusion.
    return [sum((-1)**i * math.comb(n, i) * math.comb(t - 6*i + n - 1, n - 1)
                for i in range(t//6 + 1))/6**n for t in range(5*n + 1)]


def insert(a, extra):
    boundaries = sorted({k for q in [*a, extra] for k in q})
    out = []
    for i, j in it.pairwise(boundaries):
        if any(x <= i < j <= y for x, y in [*a, extra]):
            if out and out[-1][1] == i:
                out[-1][1] = j
            else:
                out.append([i, j])
    return out


def formulas():
    for a, b, c in it.product((1, 2, 3, 12), repeat=3):
        def suffix(x):
            return str(x) if x > 1 else ""
        yield f"Na{suffix(a)}(OH{suffix(b)}){suffix(c)}", f"H{suffix(b*c)}Na{suffix(a)}O{suffix(c)}"
        yield f"((HC){suffix(a)}C{suffix(b)}){suffix(c)}", f"C{suffix((a+b)*c)}H{suffix(a*c)}"


def english(n):
    small = ("Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen "
             "Fifteen Sixteen Seventeen Eighteen Nineteen").split()
    if n < 20:
        return small[n]
    tens = ("", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety")
    for size, label in ((10**9, "Billion"), (10**6, "Million"), (1000, "Thousand"), (100, "Hundred"), (10, "")):
        if n >= size:
            q, r = divmod(n, size)
            high = english(q) + " " + label if label else tens[q]
            return high + (" " + english(r) if r else "")


def multi_sets():
    for seq in operations(list(it.product(("insert", "remove"), (1, 2))), 5):
        items, cmds, ans = [], [], []
        for t, (op, x) in enumerate(seq):
            positions = [i for i, (_, v) in enumerate(items) if v == x]
            cmds.extend([op, str(x)])
            if op == "insert":
                items.append((t, x))
                ans.append(str(not positions).lower())
            else:
                ans.append(str(bool(positions)).lower())
                if positions:
                    i = max(positions, key=items.__getitem__)
                    items[i], items[-1] = items[-1], items[i]
                    items.pop()
            for i, (_, v) in enumerate(items):
                cmds.extend(["getRandom", str(i)])
                ans.append(str(v))
        yield cmds, ans


def solve_stack(ops):
    items = []
    stream = iter(ops)
    out = []
    for op in stream:
        if op == "push":
            items.append(int(next(stream)))
        elif op == "top":
            out.append(items[-1])
        elif op == "peekMax":
            out.append(max(items))
        elif op == "pop":
            out.append(items.pop())
        elif op == "popMax":
            out.append(items.pop(~items[::-1].index(max(items))))
        else:
            counts = Counter(items)
            index = max(range(len(items)), key=lambda i:(counts[items[i]], i))
            out.append(items.pop(index))
    return out


def grids_with_obstacles():
    for a, in matrices(((1, 1), (2, 3), (3, 3)), (0, 1)):
        if a[0][0] == a[-1][-1] == 0:
            for k in range(4):
                yield a, k


def shortest(grid, k):
    m, n = len(grid), len(grid[0])
    current = {(0, 0):0}
    for length in range(m*n):
        if (m - 1, n - 1) in current:
            return length
        nxt = {}
        for (i, j), cost in current.items():
            for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 0 <= x < m and 0 <= y < n and cost + grid[x][y] <= k:
                    nxt[x, y] = min(nxt.get((x, y), k + 1), cost + grid[x][y])
        current = nxt
    return -1


def without_zero(a):
    for i in range(len(a)):
        for j in range(len(a), i, -1):
            if sum(a[i:j]) == 0:
                return without_zero(a[:i] + a[j:])
    return a


def bst_insert(t, v):
    p = paths(t)
    k = ""
    while k in p:
        k += "L" if v < p[k] else "R"
    return {**p, k:v}


def snapshots():
    commands = [("set", "0", "5"), ("set", "1", "4"), ("snap",), ("set", "0", "2")]
    for actions in operations(commands, 5):
        a, history, ops, out = [0, 0], [], [], []
        for op in actions:
            ops.extend(op)
            if len(op) == 3:
                a[int(op[1])] = int(op[2])
            else:
                out.append(len(history))
                history.append(list(a))
            for i, values in enumerate(history):
                for j, value in enumerate(values):
                    ops.extend(["get", str(j), str(i)])
                    out.append(value)
        yield 2, ops, out


def cases(check):
    check(351, arrays(range(4)), "find132pattern",
          lambda a:any(i < k < j for i, j, k in it.combinations(a, 3)))
    check(354, forests(), "levelOrder", levels)
    check(355, ((t,) for t in trees(6)), "constructFromPrePost", left_or_both, normalize=left_or_both,
          arguments=lambda t:(list(paths(t[0]).values()), [p.val for p in traverse(t[0], "LRN")]))
    check(356, ((s, a) for s in words(stop=5) for a, in arrays(("ab", "aa", "ba"), 3, 1)), "findSubstring",
          concatenations, normalize=sorted)
    check(357, ((s, a) for s in words("ab", 5, 1) for a, in arrays(("a", "b", "ab", "aa"), 2, 1)), "wordBreak", sentences)
    check(358, ((a, k) for a, in matrices() for k in (-2, 0, 1)), "numSubmatrixSumTarget", count_submatrices)
    check(359, ((s,) for s in words("abc", 6, 1)), "reorganizeString", str, equivalent=rearranged)
    check(360, ((n,) for n in range(1, 12)), "dicesProbability", dice,
          equivalent=lambda a, b:len(a) == len(b) and all(math.isclose(x, y, rel_tol=1e-12) for x, y in zip(a, b)))
    slots = [list(t) for t in it.combinations(range(4), 2)]
    check(361, ((list(seq),) for seq in operations(slots, 4)), "canAttendMeetings",
          lambda a:all(b <= x or y <= i for (i, b), (x, y) in it.combinations(a, 2)))
    check(363, it.product(intervals(), slots), "insert", insert)
    check(364, it.product(words(stop=3), words(stop=5)), "isSubsequence",
          lambda p, t:any("".join(a) == p for a in it.combinations(t, len(p))))
    check(365, ((s,) for s in words("Aac", 6)), "longestPalindrome",
          lambda s:len(s) - max(0, sum(x%2 for x in Counter(s).values()) - 1))
    check(366, ((s,) for s in words("zaA2", 5)), "frequencySort",
          lambda s:"".join(sorted(s, key=lambda c:(-s.count(c), c))))
    check(367, ((n,) for n in range(0, 2001, 3)), "countDigitOne", lambda n:"".join(map(str, range(n + 1))).count("1"))
    check(368, it.product(rectangles(), repeat=2), "computeArea", lambda a, b:len(area(a) | area(b)))
    check(370, grids(), "exist", lambda board, s, y:y, arguments=lambda t:t[:2])
    check(371, ((i,) for i in range(2, 59)), "integerBreak", max_product)
    check(374, ((t,) for t in search_trees(6, 2)), "getMinimumDifference",
          lambda t:min(abs(a - b) for a, b in it.combinations(paths(t).values(), 2)))
    check(375, formulas(), "countOfAtoms", lambda s, y:y, arguments=lambda t:t[:1])
    check(376, ((n,) for n in (*range(-10, 1025), 2**30, 2**31 - 1)), "isPowerOfTwo",
          lambda n:n in {2**p for p in range(31)})
    nums = (*range(1001), 10001, 1000001, 1000000001, 202001400, 2**31 - 1)
    check(377, ((n,) for n in nums), "numberToWords", english)
    check(379, multi_sets(), "simulate", lambda s, y:y, arguments=lambda t:t[:1])
    numbers = [*nums, 999999999999, 100010001, 10001000, 10000001, 123456789101, 101000000000]
    check(380, ((f(chinese(n)), n) for n in (*numbers, -10, -102, -1000203)
                for f in (str, lambda s:s.replace("二", "两"))), "chineseToNumber", lambda s, n:n, arguments=lambda t:t[:1])
    ops = stack_sequences([("push", "2"), ("push", "3")], [], [("pop",)], [], 7)
    check(382, ((a,) for a in ops), "frequencyStack", lambda a:solve_stack(["freq" if x == "pop" else x for x in a]))
    peaks = ((a,) for a, in arrays(range(5), 5, 3)
             if any(all(x < y for x, y in it.pairwise(a[:j + 1])) and all(x > y for x, y in it.pairwise(a[j:]))
                    for j in range(1, len(a) - 1)))
    check(383, peaks, "peakIndexInMountainArray", lambda a:a.index(max(a)))
    seq = [list(a) for a in it.chain.from_iterable(it.combinations_with_replacement(SIGNED, n) for n in range(4))]
    check(384, ((a, b, k) for a, b in it.product(seq, repeat=2) for k in range(1, len(a + b) + 1)),
          "kthSmallest", lambda a, b, k:sorted(a + b)[k - 1])
    check(385, grids_with_obstacles(), "shortestPath", shortest)
    check(386, arrays(stop=6), "removeZeroSumSublists", without_zero,
          arguments=lambda t:(linked(t[0]),), normalize=values)
    check(387, ((s,) for s in words("a中b", 6)), "lengthOfLongestSubstringTwoDistinct",
          lambda s:max((len(t) for t in spans(s) if len(set(t)) <= 2), default=0))
    check(389, ((t, x) for t in search_trees(6) for x in (-7, 8)), "insertIntoBST", bst_insert, normalize=paths)
    check(391, ((a, b, k) for a, b in it.product(seq[1:], repeat=2) for k in range(1, len(a)*len(b) + 1)),
          "kSmallestPairs", lambda a, b, k:sorted(([x, y] for x in a for y in b), key=sum)[:k])
    check(392, arrays(range(4)), "numRabbits",
          lambda a:sum(math.ceil(count/(x + 1))*(x + 1) for x, count in Counter(a).items()))
    check(396, snapshots(), "snapshotArray", lambda n, a, y:y, arguments=lambda t:t[:2])
    ops = stack_sequences([("push", "3"), ("push", "-2")], [("top",), ("peekMax",)], [("pop",), ("popMax",)], [], 5)
    check(397, ((a,) for a in ops), "maxStack", solve_stack)
    check(398, (list(map(list, t)) for t in it.product(it.product((-1, 1), repeat=2), repeat=4)),
          "fourSumCount", lambda *a:sum(sum(p) == 0 for p in it.product(*a)))
