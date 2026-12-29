"""Additional checks for CodeTop 251 through 300."""
import itertools as it
import math
import operator
from os.path import commonprefix

from .support import (Node, SIGNED, arrays, linked, matrices, nodes, operations, paths, rotate, search_trees,
                     spans, subsets, trees, values, words)
from .ranks_101_150 import circle
from .ranks_201_250 import balanced, roman


def complete(n):
    nodes = [Node(i) for i in range(n)]
    for i in range(1, n):
        parent = nodes[(i - 1)//2]
        setattr(parent, "left" if i%2 else "right", nodes[i])
    return nodes[0] if n else None


def anagrams(items):
    groups = {}
    for word in items:
        groups.setdefault(tuple(sorted(word)), []).append(word)
    return list(groups.values())


def routes(t):
    p = paths(t)
    return ["->".join(str(p[key[:i]]) for i in range(len(key) + 1))
            for key in p if key + "L" not in p and key + "R" not in p]


def trade(k, a):
    return max(sum(a[r] - a[l] for l, r in zip(chosen[::2], chosen[1::2]))
               for n in range(k + 1) for chosen in it.combinations(range(len(a)), 2*n))


def surrounded(board):
    if not board:
        return []
    m, n = len(board), len(board[0])
    cells = {(i, j) for i, row in enumerate(board) for j, v in enumerate(row) if v == "O"}
    safe = {(i, j) for i, j in cells if i in (0, m - 1) or j in (0, n - 1)}
    for _ in range(m*n):
        safe |= {(i, j) for i, j in cells if any(abs(i - x) + abs(j - y) == 1 for x, y in safe)}
    return ["".join("O" if (i, j) in safe else "X" for j in range(n)) for i in range(m)]


def distance_k(t, target, k):
    p = paths(t)
    start = next(s for s, n in p.items() if n == target)
    return sorted(v for s, v in p.items() if len(s) + len(start) - 2*len(commonprefix((s, start))) == k)


def levels(t):
    table = paths(t)
    return [[v for k, v in table.items() if len(k) == i] for i in range(1 + max(map(len, table), default=-1))]


def postfix():
    for a, b, c in it.product((-5, 0, 3), (-3, 1, 4), (-2, 2, 7)):
        funcs = {"+":operator.add, "-":operator.sub, "*":operator.mul, "/":lambda a, b:math.trunc(a/b)}
        for x, y in it.product(funcs, repeat=2):
            yield [str(a), str(b), x, str(c), y], funcs[y](funcs[x](a, b), c)


def common(t, a, b):
    p = paths(t)
    by_value = {v:k for k, v in p.items()}
    return p[commonprefix((by_value[a], by_value[b]))]


def path_count(t, v):
    p = paths(t)
    return sum(sum(p[q[:j]] for j in range(i, len(q) + 1)) == v for q in p for i in range(len(q) + 1))


def pieces(s):
    if not s:
        yield []
        return
    for bounds in subsets(range(1, len(s))):
        yield [s[i:j] for i, j in it.pairwise((0, *bounds, len(s)))]


def additive(s):
    for partition in pieces(s):
        if len(partition) < 3 or any(len(x) > 1 and x[0] == "0" for x in partition):
            continue
        a = list(map(int, partition))
        if all(a[i - 2] + a[i - 1] == a[i] for i in range(2, len(a))):
            return True
    return False


def nesting(a):
    return max(len(b) for b in subsets(sorted(a))
               if all(x < u and y < v for (x, y), (u, v) in it.pairwise(b)))


def possible_stacks(remaining, stack=(), out=()):
    if not remaining and not stack:
        yield out
    if stack:
        yield from possible_stacks(remaining, stack[:-1], out + stack[-1:])
    if remaining:
        yield from possible_stacks(remaining[1:], stack + remaining[:1], out)


def sequences():
    for n in range(7):
        allowed = set(possible_stacks(tuple(range(n))))
        for perm in it.permutations(range(n)):
            yield list(range(n)), list(perm), perm in allowed


def rotten(a):
    fresh = {(i, j) for i, row in enumerate(a) for j, x in enumerate(row) if x == 1}
    gone = {(i, j) for i, row in enumerate(a) for j, x in enumerate(row) if x == 2}
    time = 0
    while fresh:
        remove = {(i, j) for i, j in fresh if any(abs(i - r) + abs(j - c) == 1 for r, c in gone)}
        if not remove:
            return -1
        fresh -= remove
        gone |= remove
        time += 1
    return time


def hashmap(ops):
    result, entries = [], {}
    for op, key, value in ops:
        if op == 1:
            entries[key] = value
        elif op == 2:
            entries.pop(key, None)
        else:
            result.append(entries.get(key, -1))
    return result


def walls():
    rows = [[b - a for a, b in it.pairwise((0, *inner, 5))] for inner in subsets(range(1, 5))]
    for wall in it.combinations_with_replacement(rows, 3):
        yield (list(wall),)


def bricks(wall):
    return min(sum(x not in list(it.accumulate(row)) for row in wall) for x in range(1, 5))


def shorten(s):
    candidate = "".join(c + str(len(list(g))) for c, g in it.groupby(s))
    return candidate if len(candidate) < len(s) else s


def erase(intervals):
    return len(intervals) - max(len(a) for a in subsets(sorted(intervals)) if all(
        x[1] <= y[0] for x, y in it.pairwise(a)))


def combined(a, b):
    x, y = paths(a), paths(b)
    return {k:x.get(k, 0) + y.get(k, 0) for k in x.keys() | y.keys()}


def middle(result, data):
    chain = nodes(data[0])
    if result is not chain[len(chain)//2]:
        raise AssertionError("Expected the middle node of the input list")
    return values(result)


def cases(check):
    check(251, ((s,) for s in words("ab中", 6)), "lengthOfLongestSubstring",
          lambda s:max((len(t) for t in spans(s) if len(set(t)) == len(t)), default=0))
    check(253, ((t,) for t in search_trees(6, 1)), "treeToDoublyList", lambda t:sorted(paths(t).values()), normalize=circle)
    check(254, ((i,) for i in range(64)), "countNodes", lambda i:i, arguments=lambda t:(complete(t[0]),))
    check(255, ((list(rotate(a, k)),) for n in range(1, 7) for a in it.combinations_with_replacement(SIGNED, n)
                for k in range(n)), "findMin", min)
    check(256, arrays(("", "a", "ab", "ba", "bb"), 4), "groupAnagrams", anagrams)
    check(257, ((t,) for t in trees(6)), "binaryTreePaths", routes)
    check(258, ((k, a) for a, in arrays(range(3)) for k in range(4)), "maxProfit", trade,
          adapt=lambda name, t:t[::-1] if name == "stock-k-table" else t)
    check(259, it.chain([([],)], matrices(((2, 2), (3, 3), (2, 4)), "XO")), "solve", surrounded)
    check(261, ((t, x, k) for t in trees(5, 1) for x in paths(t).values() for k in range(5)),
          "distanceK", distance_k, normalize=sorted)
    check(262, arrays(stop=6), "findLengthOfLCIS",
          lambda a:max((len(s) for s in spans(a) if all(x < y for x, y in it.pairwise(s))), default=0))
    check(264, it.product(trees(3, alphabet=(0, 1)), repeat=2), "same|isSameTree", lambda a, b:paths(a) == paths(b))
    check(265, ((s,) for s in words("ab ", 6)), "reverseWords", lambda s:" ".join(w[::-1] for w in s.split(" ")))
    check(266, it.product(words("ab中", 4), words("ab中", 2, 1)), "findAnagrams",
          lambda s, p:[i for i in range(len(s) - len(p) + 1) if sorted(s[i:i + len(p)]) == sorted(p)])
    check(267, ((t,) for t in trees(6)), "levelOrderBottom", lambda t:levels(t)[::-1])
    check(268, postfix(), "evalRPN", lambda tokens, y:y, arguments=lambda t:t[:1])
    check(269, ((t, x, y) for t in search_trees(5, 2) for x, y in it.permutations(paths(t).values(), 2)),
          "lowestCommonAncestor", common)
    check(270, ((sorted(a),) for a, in arrays((-3, -1, 0, 2))), "sortedSquares", lambda a:sorted(x*x for x in a))
    check(271, ((n, k) for n in range(9) for k in range(n + 1)), "combine",
          lambda n, k:list(map(list, it.combinations(range(1, n + 1), k))))
    check(272, ((list(p),) for n in range(6) for p in it.permutations(range(n + 1), n)), "missingNumber",
          lambda a:next(iter(set(range(len(a) + 1)) - set(a))))
    check(273, it.product(trees(3, alphabet=SIGNED), range(-2, 3)), "pathSum", path_count)
    check(274, ((s,) for s in words("012", 6, 3)), "isAdditiveNumber", additive)
    check(275, ((list(map(list, a)),) for a in it.combinations_with_replacement(list(it.product(range(1, 4), repeat=2)), 4)),
          "maxEnvelopes", nesting)
    check(276, ((i,) for i in range(0, 2001, 3)), "countDigitOne", lambda n:"".join(map(str, range(n + 1))).count("1"))
    check(277, sequences(), "validateStackSequences", lambda a, b, ok:ok, arguments=lambda t:t[:2])
    check(278, ((n,) for n in range(1, 151)), "lexicalOrder", lambda n:sorted(range(1, n + 1), key=str))
    check(280, matrices(alphabet=range(3)), "orangesRotting", rotten)
    check(281, ((sorted([*s, *s, x]),) for s in subsets(range(7)) for x in range(7) if x not in s),
          "singleNonDuplicate", lambda a:next(x for x in a if a.count(x) == 1))
    check(282, arrays((-1, 0, 2), 6, 1), "productExceptSelf", lambda a:[math.prod(a[:j] + a[j + 1:]) for j in range(len(a))])
    cmds = ([1, 1, 10], [1, 1, 30], [1, 18, 20], [0, 1, 0], [0, 18, 0], [2, 1, 0])
    check(283, ((list(seq),) for seq in operations(cmds, 4)), "simulate", hashmap)
    primes = [i for i in range(2, 401) if all(i%k for k in range(2, i))]
    check(284, ((i,) for i in range(401)), "countPrimes", lambda n:sum(i < n for i in primes))
    check(285, ((roman(i), i) for i in range(1, 4000)), "romanToInt", lambda s, i:i, arguments=lambda t:t[:1])
    check(286, ((s,) for s in words("ab", 7)), "partition",
          lambda s:sorted([b for b in pieces(s) if all(t == t[::-1] for t in b)], key=lambda a:list(map(len, a))))
    check(287, ((t,) for t in trees(6)), "zigzagLevelOrder",
          lambda t:[row[::-1] if i%2 else row for i, row in enumerate(levels(t))])
    check(288, it.chain(arrays(start=1), [([1]*n,) for n in (9, 10, 99, 100)]), "middleNode",
          lambda a:a[len(a)//2:], arguments=lambda t:(linked(t[0]),), observe=middle)
    check(289, walls(), "leastBricks", bricks)
    check(291, ((a, k) for a, in arrays() for k in range(1, 5)), "subarraysDivByK",
          lambda a, k:sum(sum(b)%k == 0 for b in spans(a)))
    check(292, ((s,) for s in words("aB", 8)), "compressString", shorten)
    slots = list(it.combinations(range(4), 2))
    check(293, ((list(map(list, a)),) for a in operations(slots, 4)), "eraseOverlapIntervals", erase)
    check(294, it.product(words("ab中", 5), range(4)), "lengthOfLongestSubstringKDistinct",
          lambda s, k:max((len(t) for t in spans(s) if len(set(t)) <= k), default=0))
    check(296, ((list(range(i)),) for i in range(32)), "sortedListToBST", balanced,
          arguments=lambda t:(linked(t[0]),), normalize=paths)
    check(297, it.product(trees(3, alphabet=(-1, 3)), repeat=2), "mergeTrees", combined, normalize=paths)
    check(298, arrays(), "reverseList", lambda a:a[::-1], arguments=lambda t:(linked(t[0]),), normalize=values)
    check(299, ((list(reversed(a)),) for a in subsets(range(6))), "hanota", list)
