"""Additional checks for CodeTop 1 through 50."""
import itertools as it
import math
import statistics
from functools import lru_cache
from os.path import commonprefix

from .support import (SIGNED, arrays, linked, matrices, nodes, operations, paths, rotate, spans, stack_sequences,
                     subsets, traverse, trees, values, words)
from .ranks_101_150 import cache, commands
from .ranks_151_200 import inorder, spiral
from .ranks_201_250 import intersection_position, shared
from .ranks_251_300 import levels
from .ranks_401_450 import islands


def reverse_blocks(a, k):
    return [v for i in range(0, len(a), k) for v in (a[i:i + k][::-1] if len(a) - i >= k else a[i:])]


def two_sum(a, t):
    return next(([i, j] for j in range(len(a)) for i in range(j) if a[i] + a[j] == t), [])


def matching(s):
    before = None
    while before != s:
        before = s
        s = s.replace("()", "").replace("[]", "").replace("{}", "")
    return not s


def rising(a):
    return max(len(t) for t in subsets(a) if all(x < y for x, y in it.pairwise(t)))


def ancestor(t, u, v):
    p = paths(t)
    return p[commonprefix([k for k in p if p[k] in (u, v)])]


def targets(t):
    root, a, b = t
    items = {n.val:n for n in traverse(root)}
    return root, items[a], items[b]


def reorder(a):
    return [a[i//2] if i%2 == 0 else a[-1 - i//2] for i in range(len(a))]


def cycle(t):
    n, j = t
    head = linked([2]*n)
    if head is not None:
        items = nodes(head)
        if j >= 0:
            items[-1].next = items[j]
        head.originals = items
    return head,


def entry(out, data):
    head = data[0]
    return -1 if out is None else head.originals.index(out)


def merge(a):
    result = []
    for i, j in sorted(a):
        if result and i <= result[-1][1]:
            result[-1][1] = max(result[-1][1], j)
        else:
            result.append([i, j])
    return result


@lru_cache(None)
def edits(a, b):
    if not a or not b:
        return len(a) + len(b)
    return min(edits(a[1:], b[1:]) + (a[0] != b[0]), 1 + edits(a[1:], b), 1 + edits(a, b[1:]))


def trapped(a):
    return sum(min(max(a[:i + 1]), max(a[i:])) - v for i, v in enumerate(a))


def subsequences(a):
    return {"".join(t) for t in subsets(a)}


def restore(s):
    out = []
    for bounds in it.combinations(range(1, len(s)), 3):
        parts = [s[i:j] for i, j in it.pairwise((0, *bounds, len(s)))]
        if all(int(x) <= 255 and str(int(x)) == x for x in parts):
            out.append(".".join(parts))
    return out


def best_path(t):
    data = paths(t)
    def cost(a, b):
        q = commonprefix((a, b))
        return data[q] + sum(data[x[:j]] for x in (a, b) for j in range(len(q) + 1, len(x) + 1))
    return max(cost(a, b) for a, b in it.combinations_with_replacement(data, 2))


def versions(a, b):
    x, y = (list(map(int, s.split("."))) for s in (a, b))
    for i, j in it.zip_longest(x, y, fillvalue=0):
        if i != j:
            return 1 if i > j else -1
    return 0


def successor(a):
    return list(min((t for t in it.permutations(a) if t > tuple(a)), default=sorted(a)))


def cases(check):
    check(1, ((s,) for s in words("ab中", 6)), "lengthOfLongestSubstring",
          lambda s:max((len(t) for t in spans(s) if len(t) == len(set(t))), default=0))
    ops = ([1, 1, 2], [1, 2, 3], [1, 3, 5], [1, 1, 4], [0, 1, 0], [0, 2, 0])
    check(2, ((cap, list(seq)) for cap in (1, 2) for seq in operations(ops, 4)), "apply",
          lambda c, a:cache(c, a, lfu=False))
    check(3, arrays(), "reverseList", lambda a:a[::-1], arguments=lambda t:(linked(t[0]),), normalize=values)
    check(4, ((a, k) for a, in arrays() for k in range(1, len(a) + 1)), "findKthLargest", lambda a, k:sorted(a)[-k])
    check(5, ((a, k) for a, in arrays() for k in range(1, len(a) + 1)), "reverseKGroup", reverse_blocks,
          arguments=lambda t:(linked(t[0]), t[1]), normalize=values)
    check(6, arrays((-2, -1, 0, 1, 2), 4), "threeSum",
          lambda a:sorted(set(t for t in it.combinations(sorted(a), 3) if sum(t) == 0)), normalize=lambda v:sorted(map(tuple, v)))
    check(7, arrays(start=1, stop=6), "maxSubArray", lambda a:max(map(sum, spans(a))))
    check(8, ((s,) for s in words("a中b", 6)), "longestPalindrome",
          lambda s:max((t for t in spans(s) if t == t[::-1]), key=len, default=""))
    check(9, arrays(stop=6), "sortArray", sorted)
    check(10, it.chain([([],)], matrices(((2, 2), (2, 3), (3, 3)), "01")), "numIslands", lambda a:len(list(islands(a, "1"))))
    check(11, ((sorted(a), sorted(b)) for (a,), (b,) in it.product(arrays(stop=3), repeat=2)), "mergeTwoLists",
          lambda a, b:sorted(a + b), arguments=lambda t:tuple(map(linked, t)), normalize=values)
    check(12, ((t,) for t in trees(6)), "levelOrder", levels)
    check(13, ((list(rotate(a, k)), x) for a in subsets(range(-2, 3)) for k in range(max(len(a), 1)) for x in range(-3, 4)),
          "search", lambda a, x:a.index(x) if x in a else -1)
    check(14, ((sorted(a), sorted(b)) for (a,), (b,) in it.product(arrays(stop=3), repeat=2)), "merge",
          lambda a, b:sorted(a + b), arguments=lambda t:(t[0] + [0]*len(t[1]), len(t[0]), t[1], len(t[1])), in_place=True)
    check(15, ((a, k) for a, in arrays() for k in range(-2, 3)), "twoSum", two_sum)
    check(16, ((list(p),) for n in range(6) for p in it.permutations(range(n))), "permute",
          lambda a:sorted(it.permutations(a)), normalize=lambda v:sorted(map(tuple, v)))
    check(17, ((s,) for s in words("()[]{}", 4)), "isValid", matching)
    check(18, arrays(range(3), 6), "maxProfit", lambda a:max([0] + [y - x for x, y in it.combinations(a, 2)]))
    check(19, arrays(stop=6), "lengthOfLIS", rising)
    check(20, ((a, i, j) for a, in arrays(stop=4) for i in range(1, len(a) + 1) for j in range(i, len(a) + 1)),
          "reverseBetween", lambda a, i, j:a[:i - 1] + a[i - 1:j][::-1] + a[j:],
          arguments=lambda t:(linked(t[0]), t[1], t[2]), normalize=values)
    check(21, ((t,) for t in trees(6)), "zigzagLevelOrder",
          lambda t:[a[::-1] if i%2 else a for i, a in enumerate(levels(t))])
    check(22, ((t, a, b) for t in trees(5, 2) for a, b in it.permutations(paths(t).values(), 2)),
          "lowestCommonAncestor", ancestor, arguments=targets, normalize=lambda n:n.val)
    check(23, ((list(sets),) for sets in operations(([], [0], [-1, 2], [1, 1, 2]), 4)), "mergeKLists",
          lambda a:sorted(it.chain(*a)), arguments=lambda t:(list(map(linked, t[0])),), normalize=values)
    check(24, matrices(), "spiralOrder", spiral)
    check(25, arrays(), "reorderList", reorder, arguments=lambda t:(linked(t[0]),), in_place=True, normalize=values)
    check(26, ((n, j) for n in range(16) for j in range(-1, n)), "hasCycle", lambda n, j:j >= 0, arguments=cycle)
    choices = list(map(list, it.combinations_with_replacement(range(4), 2)))
    check(27, ((list(q),) for q in operations(choices, 3)), "merge", merge)
    numbers = [s for s in words("019", 3, 1) if s == "0" or s[0] != "0"] + ["9"*120]
    check(28, it.product(numbers, repeat=2), "addStrings", lambda x, y:str(int(x) + int(y)))
    check(29, it.product(words("a中", 4), repeat=2), "minDistance", edits)
    check(30, arrays(range(4)), "trap", trapped)
    check(31, it.product(words("a中", 4), repeat=2), "longestCommonSubsequence",
          lambda a, b:max(map(len, subsequences(a) & subsequences(b))))
    check(32, it.product(range(6), repeat=3), "getIntersectionNode", lambda a, b, t:a if t else -1,
          arguments=shared, observe=intersection_position)
    check(33, ((a, n) for a, in arrays() for n in range(1, len(a) + 1)), "removeNthFromEnd",
          lambda a, n:a[:len(a) - n] + a[len(a) - n + 1:], arguments=lambda t:(linked(t[0]), t[1]), normalize=values)
    check(34, ((sorted(a),) for a, in arrays()), "deleteDuplicates", lambda a:[x for x in a if a.count(x) == 1],
          arguments=lambda t:(linked(t[0]),), normalize=values)
    check(35, ((s,) for s in words("025", 6, 1)), "restoreIpAddresses", restore)
    check(36, ((t,) for t in trees(4, 1, SIGNED)), "maxPathSum", best_path)
    check(37, ((sorted(a), sorted(b)) for (a,), (b,) in it.product(arrays(stop=3), repeat=2) if a or b),
          "findMedianSortedArrays", lambda a, b:statistics.median(a + b))
    check(38, ((n, j) for n in range(16) for j in range(-1, n)), "detectCycle", lambda n, j:j, arguments=cycle, observe=entry)
    data = [".".join(t) for t in operations(("00", "1", "03", "100000000000"), 3, minimum=1)]
    check(39, it.product(data, repeat=2), "compareVersion", versions)
    check(40, ((a, k) for a, in arrays() for k in range(1, len(a) + 1)), "maxSlidingWindow",
          lambda a, k:[max(a[i:i + k]) for i in range(len(a) - k + 1)])
    check(41, ((t,) for t in trees(6)), "rightSideView", lambda t:[row[-1] for row in levels(t)])
    check(42, ((n,) for n in range(1, 6)), "generateParenthesis",
          lambda n:sorted(s for s in words("()", 2*n, 2*n) if matching(s)), normalize=sorted)
    check(43, ((sorted(a), t) for a, in arrays() for t in SIGNED), "search", lambda a, t:a.index(t) if t in a else -1)
    check(44, ((s,) for s in words("()", 9)), "longestValidParentheses",
          lambda s:max((len(t) for t in spans(s) if matching(t)), default=0))
    check(45, ((x,) for x in [*range(1500), 2**31 - 1, 46340**2]), "mySqrt", math.isqrt)
    check(46, arrays(), "sortList", sorted, arguments=lambda t:(linked(t[0]),), normalize=values)
    check(47, ((t,) for t in trees(6)), "inorderTraversal", inorder)
    ops = stack_sequences([("push", "2"), ("push", "-1")], [("peek",)], [("pop",)], [("empty",)], 5)
    check(48, ((a,) for a in ops), "simulate", commands)
    check(49, arrays(), "nextPermutation", successor, in_place=True)
    numbers.append("9"*200)
    check(50, it.product(numbers, repeat=2), "multiply", lambda x, y:str(int(x)*int(y)))
