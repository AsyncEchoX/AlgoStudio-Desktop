"""Additional checks for CodeTop 51 through 100."""
from collections import Counter
import itertools as it
import math
from os.path import commonprefix
import re

from .support import (SIGNED, arrays, digraphs, linked, matrices, nodes, paths, spans, stack_sequences,
                     subsets, traverse, trees, valid_order, values, words)
from .ranks_151_200 import inorder
from .ranks_201_250 import digits, path_sum
from .ranks_251_300 import pieces
from .ranks_401_450 import islands


def fewest(coins, n):
    reachable = {0}
    for i in range(n + 1):
        if n in reachable:
            return i
        reachable = {x + y for x in reachable for y in coins if x + y <= n}
    return -1


def cover(s, p):
    return min((b for b in spans(s) if Counter(p) <= Counter(b)), key=len, default="") if p else ""


def parse(s):
    token = re.match(r" *([+-]?[0-9]+)", s)
    return min(2**31 - 1, max(-2**31, int(token[1]))) if token else 0


def ranges(a, x):
    hits = [i for i, v in enumerate(a) if v == x]
    return [hits[0], hits[-1]] if hits else [-1, -1]


def expansions():
    yield "", ""
    for a, b in it.product(("z", "中", "ab"), repeat=2):
        for i, j in it.product((1, 2, 10), repeat=2):
            yield f"{i}[{a}{j}[{b}]]{b}", (a + b*j)*i + b
            yield f"{a}{i}[{b}]{j}[{a}]", a + b*i + a*j


def kth(result, data):
    head, k = data
    if result is not nodes(head)[-k]:
        raise AssertionError("Returned a different node")
    return result.val


def root_numbers(t):
    p = paths(t)
    return sum(int("".join(str(p[k[:i]]) for i in range(len(k) + 1)))
               for k in p if k + "L" not in p and k + "R" not in p)


def minimums(ops):
    stack, out = [], []
    for op in ops:
        if op == "pop":
            stack.pop()
        elif op == "top":
            out.append(stack[-1])
        elif op == "min":
            out.append(min(stack))
        else:
            stack.append(int(op))
    return out


def consecutive(a):
    return max((j - i + 1 for i in a for j in a if i <= j and set(range(i, j + 1)) <= set(a)), default=0)


def mirror(t):
    p = paths(t)
    return {k.translate(str.maketrans("LR", "RL")):v for k, v in p.items()}


def draws(seq):
    # Enumerate accepted ranges for each strategy, also verifying consumption.
    d = [x - 1 for x in seq]
    first_pair = 7*d[0] + d[1]
    basic = next((7*d[i] + d[i + 1], i + 2) for i in (0, 2, 4) if 7*d[i] + d[i + 1] < 40)
    group = next(i for i, x in enumerate(seq) if x <= 6)
    slot = next(i for i, x in enumerate(seq) if i > group and x <= 5)
    if first_pair < 40:
        recycle = first_pair, 2
    elif (x := first_pair*7 + d[2] - 280) < 60:
        recycle = x, 3
    elif (y := x*7 + d[3] - 420) < 20:
        recycle = y, 4
    else:
        recycle = 7*d[4] + d[5], 6
    return {"rand10":(1 + recycle[0]%10, recycle[1]), "rand10-basic":(1 + basic[0]%10, basic[1]),
            "rand10-bits":(seq[slot] + 5*(seq[group]%2 == 0), slot + 1)}


def rand10(name, submit, data):
    obj = submit.__self__
    obj.at, obj.draws = 0, data[0]
    value = submit()
    return name, (value, obj.at)


def path_cost(a):
    m, n = len(a), len(a[0])
    def total(down):
        y, x = 0, 0
        s = a[0][0]
        for i in range(m + n - 2):
            if i in down:
                y += 1
            else:
                x += 1
            s += a[y][x]
        return s
    return min(total(q) for q in it.combinations(range(m + n - 2), m - 1))


def sums(a, k):
    return sorted(p for n in range(k + 1) for p in it.combinations_with_replacement(sorted(a), n) if sum(p) == k)


def depth(t):
    return 1 + max(map(len, paths(t)), default=-1)


def balanced(t):
    return all(abs(depth(n.left) - depth(n.right)) <= 1 for n in traverse(t))


def square(a):
    m, n = len(a), len(a[0]) if a else 0
    return max((k*k for k in range(1, min(m, n) + 1) for i in range(m - k + 1) for j in range(n - k + 1)
                if all("0" not in row[j:j + k] for row in a[i:i + k])), default=0)


def ordered_grids():
    for target in SIGNED:
        yield [], target
    for a, in matrices():
        if all(r == sorted(r) for r in a) and all(list(c) == sorted(c) for c in zip(*a)):
            for k in SIGNED:
                yield a, k


def width(t):
    positions = {}
    for k in paths(t):
        positions.setdefault(len(k), []).append(int("1" + k.replace("L", "0").replace("R", "1"), 2))
    return max((max(q) - min(q) + 1 for q in positions.values()), default=0)


def diameter(t):
    return max((len(a) + len(b) - 2*len(commonprefix((a, b))) for a, b in it.combinations(paths(t), 2)), default=0)


def peaks(a):
    return {i for i, x in enumerate(a) if (not i or a[i - 1] < x) and (i + 1 == len(a) or a[i + 1] < x)}


def repeated(a, b):
    return max((len(t) for t in spans(a) if t in list(spans(b))), default=0)


def calculations():
    for a, b, c, x in it.product((0, 1, 12), (1, 3, 5), (1, 2, 4), (2, 9)):
        yield f"{a} - {b}/{c}*{x}", a - b//c*x
        yield f"{a} + {b} * {c} / {x}", a + b*c//x
        yield f"{a}*{b}-{c}+{x}", a*b - c + x


def cases(check):
    check(51, ((list(a), k) for a in subsets(range(1, 6)) for k in range(13)), "coinChange", fewest)
    check(52, ((n,) for n in range(46)), "climbStairs",
          lambda n:sum(math.comb(n - k, k) for k in range(n//2 + 1)))
    check(53, it.product(words("ab中", 4), words("ab中", 2)), "minWindow", cover)
    sample = ["  -00000", "-2147483648", " +2147483648", "-2147483649", "007a9", "9"*200, "  -7 8 "]
    check(54, ((s,) for s in it.chain(words("+- x02", 4), sample)), "myAtoi", parse)
    check(55, it.product((0, 1, 9, 10, 87, 999, 1098), repeat=2), "addTwoNumbers", lambda a, b:digits(a + b),
          arguments=lambda t:tuple(linked(digits(x)) for x in t), normalize=values)
    check(56, ((t,) for t in trees(6)), "buildTree", paths, normalize=paths,
          arguments=lambda t:(list(paths(t[0]).values()), inorder(t[0])))
    check(57, arrays((-1, 0, 1, 2, 3)), "firstMissingPositive",
          lambda a:next(i for i in range(1, len(a) + 2) if i not in a))
    check(58, ((list(t),) for n in range(6) for t in it.permutations(range(n))), "subsets",
          lambda a:sorted(subsets(a)), normalize=lambda a:sorted(map(tuple, a)))
    check(59, ((s,) for s in words("a 中", 6)), "reverseWords", lambda s:" ".join(s.split()[::-1]))
    check(60, ((sorted(a), k) for a, in arrays() for k in SIGNED), "searchRange", ranges)
    check(61, expansions(), "decodeString", lambda s, out:out, arguments=lambda t:t[:1])
    check(62, ((a, k) for a, in arrays() for k in range(1, len(a) + 1)), "trainingPlan", lambda a, k:a[-k],
          arguments=lambda t:(linked(t[0]), t[1]), observe=kth)
    check(63, ((t,) for t in trees(4, alphabet=(0, 1, 9))), "sumNumbers", root_numbers)
    ops = stack_sequences([("2",), ("-3",)], [("min",), ("top",)], [("pop",)], [], 5)
    check(64, ((a,) for a in ops), "simulate", minimums)
    check(65, arrays((-1, 0, 1, 3)), "longestConsecutive", consecutive)
    check(66, ((t,) for t in trees(5, alphabet=(0, 1))), "isSymmetric", lambda t:mirror(t) == paths(t))
    sizes = ((1, 1), (2, 3), (3, 3))
    check(67, it.chain([([],)], matrices(sizes, range(2))), "maxAreaOfIsland",
          lambda a:max(map(len, islands(a)), default=0))
    check(68, ((list(q) + [1, 1],) for q in it.product(range(1, 8), repeat=4)), "rand10", draws,
          invoke=rand10, equivalent=lambda expected, out:expected[out[0]] == out[1])
    check(69, matrices(alphabet=(0, 3, 5)), "minPathSum", path_cost)
    check(70, ((list(a), k) for a in subsets(range(1, 6)) for k in range(9)), "combinationSum", sums,
          normalize=lambda r:sorted(map(tuple, r)))
    check(71, arrays((-2, 0, 1), 6, 1), "maxProduct", lambda a:max(map(math.prod, spans(a))))
    check(72, ((t,) for t in trees(6)), "maxDepth", depth)
    check(73, arrays(range(3), 6), "maxProfit", lambda a:sum(max(0, y - x) for x, y in it.pairwise(a)))
    check(74, ((t,) for t in trees(7)), "isBalanced", balanced)
    check(75, it.chain([([],)], matrices(sizes, "01")), "maximalSquare", square)
    check(76, arrays(stop=6), "isPalindrome", lambda a:a == a[::-1], arguments=lambda t:(linked(t[0]),))
    check(77, arrays((0, 1, 10, 12, 121), 4, 1), "largestNumber",
          lambda a:str(max(int("".join(map(str, t))) for t in it.permutations(a))))
    check(78, ((a, k) for a, in arrays() for k in SIGNED), "subarraySum", lambda a, k:sum(sum(t) == k for t in spans(a)))
    check(79, arrays(("", "a", "ab", "abc", "b"), 4), "longestCommonPrefix", commonprefix)
    check(80, it.chain([([],)], matrices(((1, 1), (2, 2), (3, 3)), (0, 1))), "rotate",
          lambda a:list(map(list, zip(*a[::-1]))), in_place=True)
    check(81, ordered_grids(), "searchMatrix", lambda a, k:any(k in r for r in a))
    check(82, ((t,) for t in trees(7)), "widthOfBinaryTree", width)
    check(83, ((t,) for t in trees(4, alphabet=SIGNED)), "isValidBST", lambda t:inorder(t) == sorted(set(inorder(t))))
    check(84, ((t,) for t in trees(6)), "preorderTraversal", lambda t:list(paths(t).values()))
    check(85, ((t,) for t in trees(7)), "diameterOfBinaryTree", diameter)
    check(86, ((a,) for a, in arrays(stop=7, start=1) if all(x != y for x, y in it.pairwise(a))),
          "findPeakElement", peaks, equivalent=lambda expected, index:index in expected)
    check(87, it.product(trees(3, alphabet=SIGNED), range(-2, 3)), "pathSum", path_sum)
    check(88, it.product(range(1, 18), repeat=2), "uniquePaths", lambda m, n:math.comb(m + n - 2, m - 1))
    check(89, arrays(range(3), 6), "rob", lambda a:max(sum(a[i] for i in s) for s in subsets(range(len(a)))
          if all(i + 1 not in s for i in s)))
    check(90, ((k, a) for a, in arrays((1, 2, 3)) for k in (1, 4, 6, 10)), "minSubArrayLen",
          lambda k, a:min((len(t) for t in spans(a) if sum(t) >= k), default=0))
    check(91, arrays(), "swapPairs", lambda a:[a[i ^ 1] if (i ^ 1) < len(a) else x for i, x in enumerate(a)],
          arguments=lambda t:(linked(t[0]),), normalize=values)
    check(92, ((s, list(a)) for s in words(stop=5) for a in subsets(["a", "ab", "bb", "ba"])),
          "wordBreak", lambda s, a:any(set(t) <= set(a) for t in pieces(s)))
    check(93, it.product(trees(3, alphabet=SIGNED), range(-2, 3)), "hasPathSum", lambda t, k:bool(path_sum(t, k)))
    check(94, digraphs(), "canFinish", lambda n, e:any(valid_order(n, e)))
    check(95, ((a, b) for (a,), (b,) in it.product(arrays(stop=3), repeat=2)), "findLength", repeated)
    check(96, calculations(), "calculate", lambda s, y:y, arguments=lambda t:t[:1])
    check(97, ((sorted(a),) for a, in arrays()), "deleteDuplicates", lambda a:sorted(set(a)),
          arguments=lambda t:(linked(t[0]),), normalize=values)
    check(98, arrays(stop=6), "moveZeroes", lambda a:sorted(a, key=lambda x:x == 0), in_place=True)
    check(99, ((t,) for t in trees(6)), "invertTree", mirror, normalize=paths)
    check(100, ((a,) for a, in arrays(stop=6, start=1) if max(Counter(a).values())*2 > len(a)),
          "majorityElement", lambda a:sorted(a)[len(a)//2])
