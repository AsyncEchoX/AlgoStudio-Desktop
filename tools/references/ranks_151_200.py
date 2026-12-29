"""Additional checks for CodeTop 151 through 200."""
import itertools as it
import math
import statistics
from collections import Counter
from functools import lru_cache

from .support import (SIGNED, arrays, digraphs, linked, matrices, operations, paths, rotate, search_trees,
                     spans, stack_sequences, subsets, traverse, trees, valid_order, values, words)
from .ranks_101_150 import updated


def inorder(t):
    return [p.val for p in traverse(t, "LNR")]


def fibonacci(n):
    return sum(math.comb(n - i, i) for i in range(n//2 + 1)) % 1000000007


def commands(ops):
    st, out = [], []
    stream = iter(ops)
    for op in stream:
        if op == "push":
            st.append(next(stream))
        else:
            out.append(str(not st).lower() if op == "empty" else st.pop() if op == "pop" else st[-1])
    return out


def triangle_cost(a):
    return min(sum(row[sum(shifts[:j])] for j, row in enumerate(a))
               for shifts in it.product((0, 1), repeat=len(a) - 1))


def interleaved(a, b, t):
    if len(a) + len(b) != len(t):
        return False
    for chosen in it.combinations(range(len(t)), len(a)):
        if a == "".join(t[i] for i in chosen) and b == "".join(c for i, c in enumerate(t) if i not in chosen):
            return True
    return False


def shuffle(a, draws):
    # Track each original index through the given transpositions.
    out = [None]*len(a)
    for index, value in enumerate(a):
        for i in reversed(range(len(a))):
            if index == i:
                index = draws[i]
            elif index == draws[i]:
                index = i
        out[index] = value
    return [out, a]


def last(n, m):
    ring = list(range(n))
    while len(ring) > 1:
        j = (m - 1)%len(ring)
        ring = ring[j + 1:] + ring[:j]
    return ring[0]


def rectangle(grid):
    m, n = len(grid), len(grid[0]) if grid else 0
    return max(((x - i)*(y - j) for i, x in it.combinations(range(m + 1), 2)
                for j, y in it.combinations(range(n + 1), 2)
                if all("0" not in row[j:y] for row in grid[i:x])), default=0)


@lru_cache(None)
def eggs(k, n):
    if k == 1 or n <= 1:
        return n
    return min(1 + max(eggs(k - 1, f - 1), eggs(k, n - f)) for f in range(1, n + 1))


def odd_first(a):
    if sorted(a, key=lambda x:x%2, reverse=True) != a:
        raise AssertionError("Odd values must precede the even ones")
    return sorted(a)


def rooms(meetings):
    return max((sum(i <= t < j for i, j in meetings) for t, _ in meetings), default=0)


def routes(grid):
    m, n = len(grid), len(grid[0])
    total = 0
    for down in it.combinations(range(m + n - 2), m - 1):
        i=j=0
        if grid[0][0]:
            continue
        for t in range(m + n - 2):
            if t in down:
                i += 1
            else:
                j += 1
            if grid[i][j]:
                break
        else:
            total += 1
    return total


def queens(n):
    return [["."*j + "Q" + "."*(n - j - 1) for j in order] for order in it.permutations(range(n))
            if len({i + j for i, j in enumerate(order)}) == len({i - j for i, j in enumerate(order)}) == n]


def gas_starts(a, b):
    return {j for j in range(len(a)) if all(x >= 0 for x in it.accumulate(
        a[(i + j)%len(a)] - b[(i + j)%len(a)] for i in range(len(a))))} or {-1}


def base36(x, y):
    n = int(x, 36) + int(y, 36)
    s = ""
    while n:
        n, r = divmod(n, 36)
        s = "0123456789abcdefghijklmnopqrstuvwxyz"[r] + s
    return s or "0"


def spiral(a):
    out = []
    while a:
        out.extend(a[0])
        a = list(zip(*a[1:]))[::-1]
    return out


def cases(check):
    check(151, ((a,) for n in range(1, 5) for a, in arrays(range(1, n + 1), n + 1, n + 1)
                if sum(c > 1 for c in Counter(a).values()) == 1),
          "findDuplicate", lambda a:Counter(a).most_common(1)[0][0])
    check(152, it.product(search_trees(), range(-3, 5)), "deleteNode",
          lambda t, k:sorted(set(inorder(t)) - {k}), normalize=inorder)
    check(153, ((t, k) for t in search_trees() for k in range(1, len(paths(t)) + 1)),
          "kthLargest", lambda t, k:inorder(t)[-k])
    check(154, arrays((-2**31, -3, 2**31 - 1)), "medians",
          lambda a:[statistics.median(a[:k]) for k in range(1, len(a) + 1)])
    check(155, arrays(stop=6, start=1), "maxSubArray", lambda a:max(map(sum, spans(a))))
    check(157, ((n,) for n in range(101)), "fib", lambda n:fibonacci(n - 1))
    check(158, ((s,) for s in words("abc", 6)), "longestPalindromeSubseq",
          lambda s:max(len(q) for q in subsets(s) if q == q[::-1]))
    check(159, ((n,) for n in range(101)), "numWays", fibonacci)
    ops = stack_sequences([("push", "2"), ("push", "-1")], [("top",)], [("pop",)], [("empty",)], 5)
    check(160, ((x,) for x in ops), "simulate", commands)
    check(161, digraphs(), "findOrder",
          lambda n, e:{t[::-1] for t in valid_order(n, e)} or {()}, normalize=tuple, equivalent=lambda s, y:y in s)
    check(162, (([a[:1], a[1:3], a[3:]],) for a, in arrays(SIGNED, 6, 6)), "minimumTotal", triangle_cost)
    check(163, arrays(), "oddEvenList", lambda a:a[::2] + a[1::2], arguments=lambda t:(linked(t[0]),), normalize=values)
    check(164, ((n,) for n in range(21)), "returnWays",
          lambda n:sum(math.comb(n, j) for j in range(n + 1) if (2*j - n)%10 == 0))
    check(166, it.product(words(stop=2), words(stop=2), words(stop=4)), "isInterleave", interleaved)
    check(167, ((a, k) for a, in arrays(stop=4) for k in range(8)), "rotate", rotate, observe=updated(list))
    check(168, ((t,) for t in trees(6)), "buildTree", paths, normalize=paths,
          arguments=lambda t:(inorder(t[0]), [n.val for n in traverse(t[0], "LRN")]))
    check(169, ((list(range(n)), list(draws)) for n in range(1, 7)
                for draws in it.product(*(range(j + 1) for j in range(n)))), "simulate", shuffle)
    check(170, ((x,) for x in range(-200, 2000)), "isPalindrome", lambda x:str(x) == str(x)[::-1])
    check(171, ((t, k) for t in search_trees() for k in range(1, len(paths(t)) + 1)),
          "kthSmallest", lambda t, k:inorder(t)[k - 1])
    check(173, ((n,) for n in range(20)), "numTrees", lambda n:math.comb(2*n, n)//(n + 1))
    check(174, it.product(range(1, 30), range(1, 31)), "lastRemaining", last)
    sizes = ((1, 2), (2, 3), (3, 3))
    check(175, it.chain([([],)], matrices(sizes, "01")), "maximalRectangle", rectangle)
    check(176, arrays((1, 2, 3), 6, 1), "canPartition", lambda a:any(2*sum(s) == sum(a) for s in subsets(a)))
    check(178, arrays(range(4)), "triangleNumber",
          lambda a:sum(2*max(t) < sum(t) for t in it.combinations(a, 3)))
    check(179, it.product(range(1, 6), range(31)), "superEggDrop", eggs)
    check(180, arrays((-3, -2, 0, 1)), "exchange", sorted, normalize=odd_first)
    check(181, ((a, k) for a, in arrays(range(2), 7, 1) for k in range(len(a) + 1)), "longestOnes",
          lambda a, k:max((len(s) for s in spans(a) if s.count(0) <= k), default=0))
    digits = "".join(map(str, range(1, 2000)))
    check(182, ((i,) for i in range(1, len(digits) + 1)), "findNthDigit", lambda n:int(digits[n - 1]))
    check(183, ((s,) for s in words("abc", 6)), "removeDuplicateLetters",
          lambda s:min("".join(x) for x in it.combinations(s, len(set(s))) if set(x) == set(s)))
    letters = ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")
    check(184, ((s,) for s in words("23456789", 3)), "letterCombinations",
          lambda s:["".join(q) for q in it.product(*(letters[int(c) - 2] for c in s))] if s else [])
    check(185, it.product(words("abc", 5), range(1, 5)), "longestSubstring",
          lambda s, k:max((len(t) for t in spans(s) if min(Counter(t).values()) >= k), default=0))
    slots = list(it.combinations(range(5), 2))
    check(186, (([list(pair) for pair in a],) for a in operations(slots, 3)), "minMeetingRooms", rooms)
    check(187, matrices(sizes, (0, 1)), "uniquePathsWithObstacles", routes)
    check(189, ((a, k) for a, in matrices(((2, 2), (3, 3))) if all(x == sorted(x) for x in a)
                and all(list(y) == sorted(y) for y in zip(*a)) for k in range(1, len(a)**2 + 1)),
          "kthSmallest", lambda a, k:sorted(it.chain(*a))[k - 1])
    check(190, ((n,) for n in range(1, 7)), "solveNQueens", queens)
    check(191, ((a, b) for n in range(4) for a, in arrays(range(3), n, n) for b, in arrays(range(3), n, n)),
          "canCompleteCircuit", gas_starts, equivalent=lambda s, v:v in s)
    check(192, ((a, k) for a, in arrays(("ab", "a", "b"), 5, 1) for k in range(1, len(set(a)) + 1)), "topKFrequent",
          lambda a, k:sorted(set(a), key=lambda x:(-a.count(x), x))[:k])
    check(194, arrays("a0 "), "reverseString", lambda a:"".join(reversed(a)))
    check(195, ((a, t) for a, in arrays(range(3), 5, 1) for t in (-4, -1, 0, 1, 3)), "findTargetSumWays",
          lambda a, t:sum(sum(i*j for i, j in zip(a, s)) == t for s in it.product((-1, 1), repeat=len(a))))
    ugly = sorted(2**x*3**y*5**z for x, y, z in it.product(range(15), repeat=3))
    check(196, ((i,) for i in range(1, 101)), "nthUglyNumber", lambda n:ugly[n - 1])
    check(197, it.product(words("0az1", 2, 1), repeat=2), "add36", base36)
    check(198, matrices(), "spiralOrder", spiral)
    check(199, ((t,) for t in trees(6)), "invertTree",
          lambda t:{k.translate(str.maketrans("LR", "RL")):v for k, v in paths(t).items()}, normalize=paths)
