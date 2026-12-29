"""Additional checks for CodeTop 201 through 250."""
from collections import Counter
from functools import lru_cache
import itertools as it
import math
import posixpath
import string

from .support import (SIGNED, arrays, linked, matrices, nodes, operations, paths, rotate, spans,
                     subsets, trees, values, words)
from .ranks_151_200 import fibonacci


def roman(n):
    digits = (("", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"),
              ("", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"),
              ("", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"),
              ("", "M", "MM", "MMM"))
    return "".join(digits[i][n//10**i%10] for i in reversed(range(4)))


def square_count(n):
    frontier = {0}
    for i in range(n + 1):
        if n in frontier:
            return i
        frontier = {x + j*j for x in frontier for j in range(1, math.isqrt(n - x) + 1)}


def max_swap(x):
    chars = list(str(x))
    best = x
    for i, j in it.combinations(range(len(chars)), 2):
        a = chars.copy()
        a[i], a[j] = a[j], a[i]
        best = max(best, int("".join(a)))
    return best


def digits(n):
    return list(map(int, reversed(str(n))))


def chinese(n):
    if n == 0:
        return "零"
    names = "零一二三四五六七八九"
    magnitudes = ("", "万", "亿")
    parts, previous = [], None
    for i, c in enumerate(str(abs(n))):
        place = len(str(abs(n))) - 1 - i
        if c == "0":
            continue
        if previous is not None:
            if place//4 != previous//4:
                parts.append(magnitudes[previous//4])
                gap = place%4 < 3 or previous//4 - place//4 > 1
            else:
                gap = previous - place > 1
            if gap:
                parts.append("零")
        if previous is not None or c != "1" or place%4 != 1:
            parts.append(names[int(c)])
        if place%4:
            parts.append("十百千"[place%4 - 1])
        previous = place
    parts.append(magnitudes[previous//4])
    return ("负" if n < 0 else "") + "".join(parts)


@lru_cache(None)
def max_product(n):
    return max((i*max(n - i, max_product(n - i)) for i in range(1, n)), default=0)


def minimum_depth(t):
    p = paths(t)
    return min((len(k) + 1 for k in p if k + "L" not in p and k + "R" not in p), default=0)


def runs(text):
    out = []
    for ch, group in it.groupby(text):
        size = len(list(group))
        out.extend(ch + (str(size) if size > 1 else ""))
    return out


def compressed(n, data):
    if type(n) != int or not 0 <= n <= len(data[0]):
        raise AssertionError("Invalid prefix length")
    return data[0][:n]


def partitions(s):
    cuts = [i for i in range(len(s) + 1) if set(s[:i]).isdisjoint(s[i:])]
    return [b - a for a, b in it.pairwise(cuts)]


def shared(t):
    a, b, tail = t
    common = linked([2]*tail)
    def attach(n):
        head = linked([2]*n)
        if head is None:
            return common
        nodes(head)[-1].next = common
        return head
    return attach(a), attach(b)


def intersection_position(hit, data):
    a, b = map(nodes, data)
    common = next((p for p in a if p in b), None)
    if common is not hit:
        raise AssertionError("The intersection must be the original shared object")
    return -1 if hit is None else a.index(hit)


def restore(result, data):
    return result, data[0]


def random_sets():
    actions = ("insert", "remove")
    for seq in operations(list(it.product(actions, (1, 3, 7))), 4):
        a, cmds, ans = [], [], []
        for op, v in seq:
            ok = v not in a if op == "insert" else v in a
            cmds.extend([op, str(v)])
            if ok:
                if op == "insert":
                    a.append(v)
                else:
                    i = a.index(v)
                    a[i], a[-1] = a[-1], a[i]
                    a.pop()
            ans.append(str(ok).lower())
            for i, c in enumerate(a):
                cmds.extend(["getRandom", str(i)])
                ans.append(str(c))
        yield cmds, ans


def pizza(grid, k):
    apples = sum(r.count("A") for r in grid)
    if apples < k or k == 1:
        return int(apples >= k)
    return sum(pizza(grid[i:], k - 1) for i in range(1, len(grid)) if any("A" in row for row in grid[:i])) + sum(
        pizza([row[j:] for row in grid], k - 1) for j in range(1, len(grid[0])) if any("A" in row[:j] for row in grid))


def cancel(text):
    while True:
        for i in range(1, len(text)):
            if text[i] == text[i - 1]:
                text = text[:i - 1] + text[i + 1:]
                break
        else:
            return text


def max_matrix(a):
    def candidates():
        for i, h in it.combinations(range(len(a) + 1), 2):
            for j, w in it.combinations(range(len(a[0]) + 1), 2):
                yield - sum(sum(row[j:w]) for row in a[i:h]), [i, j, h - 1, w - 1]
    return min(candidates())[1]


def rob_tree(t):
    p = paths(t)
    return max(sum(p[k] for k in chosen) for chosen in subsets(p)
               if all(not k or k[:-1] not in chosen for k in chosen))


def zigzag(s, n):
    if n == 1:
        return s
    period = list(range(n)) + list(range(n - 2, 0, -1))
    return "".join(c for _, c in sorted(zip(it.cycle(period), s), key=lambda item:item[0]))


def path_sum(t, k):
    data = paths(t)
    out = []
    for p in data:
        if p + "L" not in data and p + "R" not in data:
            line = [data[p[:i]] for i in range(len(p) + 1)]
            if sum(line) == k:
                out.append(line)
    return out


def puzzles():
    # A Latin square with Sudoku box offsets. Removing one column or all copies
    # of one digit leaves exactly one forced cell per affected row.
    for shift in range(9):
        answer = ["".join(str((shift + 3*i + i//3 + j)%9 + 1) for j in range(9)) for i in range(9)]
        for j in range(9):
            board = [[v if k != j else "." for k, v in enumerate(r)] for r in answer]
            yield board, answer
            yield [list(r.replace(str(j + 1), ".")) for r in answer], answer
        board = [list(r) for r in answer]
        board[0][0], board[0][1], board[3][0] = board[0][1], ".", "."
        yield board, []


def next_number(n):
    if n == 2147483647:
        return -1
    return min((v for p in it.permutations(str(n)) if n < (v := int("".join(p))) < 2**31), default=-1)


def balanced(a, prefix=""):
    if not a:
        return {}
    m = len(a)//2
    return {prefix:a[m], **balanced(a[:m], prefix + "L"), **balanced(a[m + 1:], prefix + "R")}


def cases(check):
    check(202, ((i,) for i in range(1, 4000)), "intToRoman", roman)
    check(203, ((s,) for s in words("abc", 6)), "countSubstrings", lambda s:sum(t == t[::-1] for t in spans(s)))
    check(204, ((i,) for i in range(81)), "numSquares", square_count)
    check(205, (("/" + "/".join(s),) for s in operations(("", "a", "b", ".", "..", "..."), 4)),
          "simplifyPath", lambda p:posixpath.normpath("///" + p))
    check(206, ((int(t),) for t in words("0294", 5, 1)), "maximumSwap", max_swap)
    check(207, it.product((0, 1, 9, 10, 87, 999, 1098), repeat=2), "addTwoNumbers", lambda a, b:digits(a + b),
          arguments=lambda t:tuple(linked(digits(x)) for x in t), normalize=values)
    check(208, ((a, b) for (a,), (b,) in it.product(arrays(stop=3), repeat=2)), "intersection",
          lambda a, b:sorted(set(a) & set(b)), normalize=sorted)
    check(209, ((a,) for a, in arrays(stop=6, start=1) if 2*max(Counter(a).values()) > len(a)),
          "majorityElement", lambda a:sorted(a)[len(a)//2])
    numbers = [0, -2**31, 2**31 - 1, 10000001, 100000001, 100010001, 100001000, 100010100]
    numbers.extend(sign*(v*10**k + r) for k in range(1, 9) for v in (1, 2, 10, 11)
                   for sign in (-1, 1) for r in (0, 1, 10, 101, 1008, 10000))
    check(210, ((v,) for v in numbers), "toChinese", chinese)
    check(211, ((a, t) for a, in arrays(stop=6, start=4) for t in (-1, 0, 2)), "fourSum",
          lambda a, t:sorted({tuple(sorted(b)) for b in it.combinations(a, 4) if sum(b) == t}), normalize=lambda r:list(map(tuple, r)))
    check(212, ((n,) for n in range(2, 59)), "integerBreak", max_product)
    check(213, ((t,) for t in trees(6)), "minDepth", minimum_depth)
    check(214, it.chain(arrays("ab0", 6, 1), [(list("a"*n + "bc"*3),) for n in (9, 10, 11, 99, 100)]),
          "compress", runs, observe=compressed)
    check(215, arrays(stop=6), "nextGreaterElements",
          lambda a:[next((x for x in a[i + 1:] + a[:i] if x > v), -1) for i, v in enumerate(a)])
    check(216, ((a, k) for a, in arrays() for k in range(len(a) + 1)), "smallestK", lambda a, k:sorted(a)[:k], normalize=sorted)
    check(217, ((a, x) for a, in arrays() for x in SIGNED), "partition", lambda a, x:sorted(a, key=lambda v:v >= x),
          arguments=lambda t:(linked(t[0]), t[1]), normalize=values)
    check(218, ((s,) for s in words("abc", 6)), "partitionLabels", partitions)
    check(219, ((list(a),) for a in it.combinations_with_replacement(range(14), 5)), "isStraight",
          lambda a:any((Counter(a) - Counter({0:5})) <= Counter(range(i, i + 5)) for i in range(1, 10)))
    check(220, it.product(range(6), repeat=3), "getIntersectionNode", lambda a, b, t:a if t else -1,
          arguments=shared, observe=intersection_position)
    check(221, ((sorted(a),) for a, in arrays(stop=6)), "removeDuplicates",
          lambda a:[x for i, x in enumerate(a) if a[:i].count(x) < 2], observe=compressed)
    check(222, it.product(words(stop=5), words(stop=3)), "numDistinct",
          lambda s, t:sum("".join(x) == t for x in it.combinations(s, len(t))))
    check(223, ((a,) for n in range(2, 6) for a, in arrays(range(n), n, n) if len(set(a)) < n), "findRepeatNumber",
          lambda a:(next(x for j, x in enumerate(a) if x in a[:j]), a), observe=restore)
    check(224, random_sets(), "simulate", lambda s, y:y, arguments=lambda t:t[:1])
    check(225, ((a, k) for a, in matrices(((2, 2), (2, 3), (3, 3)), ".A") for k in range(1, 4)), "ways", pizza)
    check(226, ((n,) for n in range(31)), "fib", lambda n:fibonacci(n - 1))
    check(227, ((s,) for s in words("abc", 6, 1)), "repeatedSubstringPattern",
          lambda s:any(s == s[:i]*(len(s)//i) for i in range(1, len(s))))
    titles = words(string.ascii_uppercase, 3, 1)
    check(228, enumerate(titles, 1), "convertToTitle", lambda i, s:s, arguments=lambda t:t[:1])
    check(229, ((s,) for s in words("abc", 6)), "removeDuplicates", cancel)
    check(230, ((list(rotate(a, k)),) for n in range(1, 7) for a in it.combinations_with_replacement(SIGNED, n)
                for k in range(n)), "findMin", min)
    check(233, matrices(), "getMaxMatrix", max_matrix)
    check(234, ((list(p),) for p in sorted(set(it.permutations([-2**31, 2**31 - 1, -1, -1, 0, 0])))),
          "singleNumber", lambda a:sorted(x for x in a if a.count(x) == 1), normalize=sorted)
    check(235, ((x,) for x in [*range(1024), 2**32 - 1, 2**31, 2**31 + 3]), "hammingWeight", int.bit_count)
    check(236, ((t,) for t in trees(4, alphabet=(0, 1, 3))), "rob", rob_tree)
    check(237, arrays((0, 3, 31, 313), 4, 1), "minNumber",
          lambda a:min("".join(map(str, p)) for p in it.permutations(a)))
    check(238, it.product(words("aZ中", 4), range(1, 6)), "convert", zigzag)
    check(239, it.product(trees(3, alphabet=SIGNED), range(-2, 3)), "pathSum", path_sum)
    check(240, puzzles(), "solveSudoku", lambda p, s:s, arguments=lambda t:t[:1])
    check(241, it.product(words(start=1, stop=3), words(stop=5)), "checkInclusion",
          lambda p, s:any(sorted(p) == sorted(s[i:i + len(p)]) for i in range(len(s) - len(p) + 1)))
    check(242, ((int(s),) for s in words("012", 5, 1) if s[0] != "0"), "nextGreaterElement", next_number)
    check(244, ((sorted(a), t) for a, in arrays() for t in SIGNED), "search", list.count)
    check(246, arrays(range(2), 8), "findMaxLength",
          lambda a:max((len(b) for b in spans(a) if sum(b)*2 == len(b)), default=0))
    check(248, ((list(range(i)),) for i in range(32)), "sortedArrayToBST", balanced, normalize=paths)
    check(249, it.product(words("abc", 3), repeat=2), "isAnagram", lambda a, b:sorted(a) == sorted(b))
