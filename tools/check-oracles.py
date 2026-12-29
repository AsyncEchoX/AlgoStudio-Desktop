"""Compare trusted solution exports with independent small-input references.

The checks cover all published ranks and every listed method. Use Python 3.11+
with a trusted exercise ZIP. These tests execute
the standalone solution methods in the exercise ZIP, without UI annotations.
"""
import __future__
import argparse
import collections
import copy
import functools
import ipaddress
import itertools
import math
import re
import sys
import statistics
import zipfile
from importlib import import_module
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

from references import (ranks_001_050,
                        ranks_051_100,
                        ranks_101_150,
                        ranks_151_200,
                        ranks_201_250,
                        ranks_251_300,
                        ranks_301_350,
                        ranks_351_400,
                        ranks_401_450,
                        ranks_451_500)

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "algo-library/src/main/resources"


def compare(pack, rank, inputs, method, reference, *, normalize=lambda answer: answer,
            in_place=False, arguments=lambda t: t, observe=None, equivalent=None,
            adapt=None, invoke=None):
    """Compare every implementation with the same reference.

    arguments builds the linked structures. adapt handles a different parameter
    order. invoke handles stateful APIs such as rand7. observe can check links
    and in-place changes. equivalent accepts multiple legal outputs or small
    floating-point deviations for a specific exercise.
    """
    table = (RESOURCES / "solutions.tsv").read_text(encoding="utf8").splitlines()
    functions = {}
    for line in table:
        position, name, _ = line.split("\t")
        if int(position) != rank:
            continue
        path = f"AlgoStudio-Exercises/{name}/python/solution/Solution.py"
        environment = {"__name__": "check_" + name}
        # Python 3.14 defers annotation evaluation. Older versions would try
        # to subscript a method named list when evaluating a later list[int].
        flags = __future__.annotations.compiler_flag if sys.version_info < (3, 14) else 0
        exec(compile(pack.read(path), path, "exec", flags=flags), environment)
        instance = environment["Solution"]()
        choices = [t for t in method.split("|") if hasattr(instance, t)]
        if len(choices) != 1:
            raise ValueError(f"{name} expected exactly one entry point from {method}")
        functions[name] = getattr(instance, choices[0])
    if len(functions) < 2:
        raise ValueError(f"Missing solutions for rank {rank}")
    count = 0
    for args in inputs:
        expected = reference(*args)
        for name, submit in functions.items():
            data = copy.deepcopy(arguments(args))
            if adapt is not None:
                data = adapt(name, data)
            result = invoke(name, submit, data) if invoke else submit(*data)
            if method == "roundTrip" and data[0] is not None and result is data[0]:
                raise AssertionError(f"{name} returned the original root")
            if in_place == "prefix":
                if type(result) != int or not 0 <= result <= len(data[0]):
                    raise AssertionError(f"{name} invalid retained length")
                result = sorted(data[0][:result])
            elif in_place and result is not None:
                raise AssertionError(f"{name} expected an in-place update")
            actual = normalize(data[0] if in_place is True else result)
            if observe is not None:
                actual = observe(result, data)
            if not (equivalent(expected, actual) if equivalent else actual == expected):
                raise AssertionError(f"{name} {args!r}: {actual!r} != {expected!r}")
        count += 1
    if not count:
        raise ValueError(f"No checks for {rank}")
    return f"{rank}\t{count}\t{len(functions)}\t{count * len(functions)}\tPASS"


def rotations():
    # Nondecreasing arrays over [-2,2], all rotations, present and absent targets.
    for length in range(11):
        for sequence in itertools.combinations_with_replacement(range(-2, 3), length):
            for offset in range(max(length, 1)):
                data = list(sequence[offset:] + sequence[:offset])
                for target in range(-3, 4):
                    yield data, target


def mountains():
    # Strictly increasing on the way up, strictly decreasing on the way down.
    for peak in range(2, 7):
        sides = [list(choice) for k in range(1, peak + 1)
                 for choice in itertools.combinations(range(peak), k)]
        for left in sides:
            for right in sides:
                data = left + [peak] + right[::-1]
                for target in range(-1, peak + 2):
                    yield data, target


def two():
    for n in range(2, 9):
        for data in itertools.combinations_with_replacement(range(-2, 4), n):
            counts = collections.Counter(x + y for x, y in itertools.combinations(data, 2))
            for target, count in counts.items():
                if count == 1:
                    yield list(data), target


def ordered(data, target):
    return next([i + 1, j + 1] for i, j in itertools.combinations(range(len(data)), 2)
                if data[i] + data[j] == target)


def matrices():
    for m, n in ((0, 0), (1, 1), (1, 4), (4, 1), (2, 3), (3, 3)):
        for cells in itertools.product(range(-1, 2), repeat=m * n):
            if any((i % n and cells[i] < cells[i - 1]) or (i >= n and cells[i] < cells[i - n])
                   for i in range(m * n)):
                continue
            data = [list(cells[i*n:i*n+n]) for i in range(m)]
            for target in range(-2, 3):
                yield data, target


def strings():
    for length in range(8):
        for word in itertools.product("ABC", repeat=length):
            for cost in range(length + 1):
                yield "".join(word), cost


def best_window(s, k):
    best = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            if j - i - max(collections.Counter(s[i:j]).values()) <= k:
                best = max(best, j - i)
    return best


def graphs():
    # Every labeled, undirected simple graph on 1..6 vertices.
    for n in range(1, 7):
        pairs = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            graph = [[] for _ in range(n)]
            for i, (u, v) in enumerate(pairs):
                if mask >> i & 1:
                    graph[u].append(v)
                    graph[v].append(u)
            yield (graph,)


def colorable(graph):
    edges = [(u,v) for u, adjacent in enumerate(graph) for v in adjacent if u < v]
    # Fix the final vertex to one color. Swapping the colors preserves validity.
    return any(all((mask >> u & 1) != (mask >> v & 1) for u, v in edges)
               for mask in range(1 << (len(graph) - 1)))


def linear(data, target):
    return data.index(target) if target in data else -1




# The references below deliberately use small finite domains. They compare the
# exported methods to enumeration or a second definition of the problem, not to
# another translation of the lesson. Mutable arguments are copied per solution.
def arrays(values, stop, start=0):
    for n in range(start, stop + 1):
        for seq in itertools.product(values, repeat=n):
            yield (list(seq),)


def words(letters, stop, start=0):
    for n in range(start, stop + 1):
        for seq in itertools.product(letters, repeat=n):
            yield "".join(seq)


def spans(a):
    for i in range(len(a)):
        for j in range(i + 1, len(a) + 1):
            yield a[i:j]


def subsets(a):
    for n in range(len(a) + 1):
        yield from itertools.combinations(a, n)


def profits(prices, limit, wait):
    def choose(day, left):
        if not left:
            return 0
        return max((prices[j] - prices[i] + choose(j + wait + 1, left - 1)
                    for i, j in itertools.combinations(range(day, len(prices)), 2)
                    if prices[j] > prices[i]), default=0)
    return choose(0, limit)


def jump(nums):
    land = {0} if nums else set()
    for i in range(len(nums)):
        if i in land:
            land.update(range(i + 1, i + nums[i] + 1))
    return len(nums) - 1 in land


def decoding(s):
    if not s:
        return 1
    return sum(decoding(s[len(x):]) for x in map(str, range(1, 27)) if s.startswith(x))


def balanced(text):
    depth = 0
    for c in text:
        depth += (c == "(") - (c == ")")
        if depth < 0:
            return False
    return depth == 0


def star_balance(text):
    for choices in itertools.product(["", "(", ")"], repeat=text.count("*")):
        it = iter(choices)
        if balanced("".join(next(it) if c == "*" else c for c in text)):
            return True
    return False


def safe_deletions(text):
    positions = [i for i, c in enumerate(text) if c in "()"]
    for n in range(len(positions) + 1):
        answers = set()
        for removed in itertools.combinations(positions, n):
            kept = "".join(c for i, c in enumerate(text) if i not in removed)
            if balanced(kept):
                answers.add(kept)
        if answers:
            return sorted(answers)


def exact_24(cards):
    # Try every leaf order, tree split and arithmetic operator using rationals.
    @functools.cache
    def values(a):
        if len(a) == 1:
            return {Fraction(a[0])}
        result = set()
        for split in range(1, len(a)):
            for left in values(a[:split]):
                for right in values(a[split:]):
                    result.update((left + right, left - right, left * right))
                    if right:
                        result.add(left / right)
        return result
    return any(24 in values(order) for order in set(itertools.permutations(cards)))


def count_lis(nums):
    if not nums:
        return 0
    lengths = collections.Counter(len(a) for a in subsets(nums) if all(x < y for x, y in zip(a, a[1:])))
    return lengths[max(lengths)]


def repeated(text):
    for size in range(len(text) - 1, 0, -1):
        for i in range(len(text) - size):
            if text[i:i + size] in text[i + 1:]:
                return text[i:i + size]
    return ""


def split_cost(nums, k):
    def cost(splits):
        boundaries = (0, *splits, len(nums))
        return max(sum(nums[i:j]) for i, j in zip(boundaries, boundaries[1:]))
    return min(cost(splits) for splits in itertools.combinations(range(1, len(nums)), k - 1))


def postorders(keys):
    if not keys:
        yield ()
        return
    for i, root in enumerate(keys):
        for left in postorders(keys[:i]):
            for right in postorders(keys[i + 1:]):
                yield left + right + (root,)


def early_cases(check):
    signed = (-1, 0, 1)
    check(101, arrays(signed, 7), "dailyTemperatures",
          lambda a: [next((j - i for j in range(i + 1, len(a)) if a[j] > x), 0) for i, x in enumerate(a)])
    check(106, arrays(range(4), 6), "maxArea",
          lambda a: max(((j - i) * min(a[i], a[j]) for i, j in itertools.combinations(range(len(a)), 2)), default=0))
    check(110, arrays(signed, 5), "permuteUnique",
          lambda a: sorted(set(itertools.permutations(a))), normalize=lambda x: sorted(map(tuple, x)))
    check(112, arrays(range(4), 6), "canJump", jump)
    check(114, arrays(range(3), 7), "maxProfit", lambda a: profits(a, 2, 0))
    check(115, ((s, k) for s in words("012", 6, 1) for k in range(len(s) + 1)), "removeKdigits",
          lambda s, k: "".join(min(itertools.combinations(s, len(s) - k))).lstrip("0") or "0")
    check(118, arrays(signed, 7), "reversePairs",
          lambda a: sum(x > y for x, y in itertools.combinations(a, 2)))
    check(141, ((s,) for s in words("0127", 6, 1)), "numDecodings", decoding)
    check(144, ((n, k) for n in range(1, 121) for k in range(1, n + 1)), "findKthNumber",
          lambda n, k: sorted(range(1, n + 1), key=str)[k - 1])
    patterns = ["".join(p) for n in range(4) for p in itertools.product(("a", "b", ".", "a*", "b*", ".*"), repeat=n)]
    check(149, itertools.product(words("ab", 4), patterns), "isMatch", lambda t, p: re.fullmatch(p, t) is not None)
    check(156, ((s,) for s in words("()*", 7)), "checkValidString", star_balance)
    check(172, itertools.product(words("ab", 4), words("ab?*", 4)), "isMatch",
          lambda t, p: re.fullmatch(p.replace("*", ".*").replace("?", "."), t) is not None)
    check(177, ((list(a),) for a in itertools.combinations_with_replacement(range(1, 10), 4)), "judgePoint24", exact_24)
    check(188, arrays(signed, 6), "findNumberOfLIS", count_lis)
    check(193, arrays(range(4), 6), "largestRectangleArea",
          lambda a: max((min(s) * len(s) for s in spans(a)), default=0))
    check(201, ((s,) for s in words("abc", 7)), "longestDupSubstring", repeated)
    check(231, arrays((1, 2, 3), 6), "maxSumDivThree",
          lambda a: max(sum(s) for s in subsets(a) if sum(s) % 3 == 0))
    check(232, ((list(a), n) for m in range(1, 5) for a in itertools.combinations([1, 2, 3, 9], m)
                for n in range(1, 250)), "atMostNGivenDigitSet",
          lambda a, n: sum(set(str(x)) <= set(map(str, a)) for x in range(1, n + 1)))
    check(243, ((a, k) for a, in arrays((-1, 0, 2), 6) for k in range(1, 6)), "shortestSubarray",
          lambda a, k: min((len(s) for s in spans(a) if sum(s) >= k), default=-1))
    check(245, ((a, k) for a, in arrays(range(3), 6, 1) for k in range(1, len(a) + 1)), "splitArray", split_cost)
    check(252, ((s,) for s in words("a()", 6)), "removeInvalidParentheses", safe_deletions, normalize=sorted)
    orders = {n: set(postorders(tuple(range(n)))) for n in range(8)}
    check(260, ((list(p),) for n in orders for p in itertools.permutations(range(n))), "verifyPostorder",
          lambda a: tuple(a) in orders[len(a)])
    check(279, ((a, k) for a, in arrays(range(3), 6) for k in range(1, 6)), "checkSubarraySum",
          lambda a, k: any(len(s) >= 2 and sum(s) % k == 0 for s in spans(a)))
    check(295, ((s,) for s in words("abc", 7)), "validPalindrome",
          lambda s: s == s[::-1] or any(t == t[::-1] for t in (s[:i] + s[i + 1:] for i in range(len(s)))))



def grids(shapes, alphabet):
    for rows, cols in shapes:
        for seq in itertools.product(alphabet, repeat=rows * cols):
            yield ([list(seq[i*cols:(i+1)*cols]) for i in range(rows)],)


def divided(nums, k):
    # Enumerate set partitions, always including the first element in the next set.
    if k == 1:
        return True
    total = sum(nums)
    if total % k:
        return False
    for indices in subsets(list(range(1, len(nums)))):
        if nums[0] + sum(nums[i] for i in indices) == total // k:
            if divided([nums[i] for i in range(1, len(nums)) if i not in indices], k - 1):
                return True
    return False


def quotient(x, y):
    q = abs(x) // abs(y)
    return min(2**31 - 1, -q if (x < 0) != (y < 0) else q)


def asteroids(nums):
    # Keep rewriting the first adjacent collision until there are none left.
    while True:
        for i, (x, y) in enumerate(zip(nums, nums[1:])):
            if x > 0 > y:
                survivor = [x] if x > -y else [y] if x < -y else []
                nums = nums[:i] + survivor + nums[i+2:]
                break
        else:
            return nums


@functools.cache
def burst(nums):
    a = (1, *nums, 1)
    return max((a[i] * x * a[i+2] + burst(nums[:i] + nums[i+1:]) for i, x in enumerate(nums)), default=0)


def lock_distance(dead, target):
    # Each wheel moves independently if no codes are forbidden.
    if not dead:
        return sum(min(int(c), 10 - int(c)) for c in target)
    if "0000" in dead or target in dead:
        return -1
    # Cases with blocked paths include an isolated start, an isolated goal
    # and a 2-step detour around one blocked digit.
    if len(dead) == 8:
        for center in ("0000", target):
            neighbors = {center[:i] + str((int(center[i]) + d) % 10) + center[i+1:]
                         for d in (-1, 1) for i in range(4)}
            if set(dead) == neighbors:
                return -1
    if dead == ["0001"] and target == "0002":
        return 4
    raise ValueError("Unspecified lock reference")


def locks():
    for target in ["0000", "0001", "9999", "1111", "1234", "5055", "5555", "9786"]:
        yield [], target
    yield ["0000"], "0000"
    yield ["9876"], "9876"
    yield ["0001"], "0002"
    for digit in (0, 5):
        corner = str(digit) * 4
        neighbors = [corner[:i] + str((digit + direction) % 10) + corner[i+1:]
                     for direction in (-1, 1) for i in range(4)]
        yield neighbors, "5555"


def mountain(a):
    return any(all(x < y for x, y in zip(a[:p], a[1:p+1])) and
               all(x > y for x, y in zip(a[p:], a[p+1:])) for p in range(1, len(a)-1))


def winning(nums):
    def best(a):
        if not a:
            return 0
        return sum(a) - min(best(a[1:]), best(a[:-1]))
    return 2 * best(nums) >= sum(nums)


def trapped(a):
    # For each water level, count low cells that cannot drain to the frame.
    m, n = len(a), len(a[0])
    total = 0
    for level in range(1, max(map(max, a))+1):
        low = {(r, c) for r in range(m) for c in range(n) if a[r][c] < level}
        outside = {p for p in low if p[0] in (0, m-1) or p[1] in (0, n-1)}
        while outside:
            low -= outside
            outside = low & {(i+dr, j+dc) for i, j in outside for dr, dc in ((-1,0),(0,1),(1,0),(0,-1))}
        total += len(low)
    return total


@functools.cache
def queens(n):
    # A permutation already guarantees unique columns. Test the two diagonals.
    rows = ["." * x + "Q" + "." * (n - 1 - x) for x in range(n)]
    return [[rows[col] for col in order] for order in itertools.permutations(range(n))
            if len({i - v for i, v in enumerate(order)}) == n == len({i + v for i, v in enumerate(order)})]


def zeroed(a):
    return [[0 if 0 in row or any(other[j] == 0 for other in a) else x
             for j, x in enumerate(row)] for row in a]


def collinear(points):
    return max((sum((x - x1) * (y2 - y1) == (x2 - x1) * (y - y1) for x, y in points)
                for (x1, y1), (x2, y2) in itertools.combinations(points, 2)), default=1)


def interleaved(a, b, n):
    # Enumerate subsequences from both sources and every valid shuffle.
    for k in range(max(0, n-len(b)), min(len(a), n)+1):
        for left in itertools.combinations(a, k):
            for right in itertools.combinations(b, n-k):
                for slots in itertools.combinations(range(n), k):
                    x, y = iter(left), iter(right)
                    yield [next(x) if i in slots else next(y) for i in range(n)]


def window_medians(a, k):
    return [statistics.median(a[i:i+k]) for i in range(len(a)-k+1)]


def arithmetic(a):
    return max(len(t) for t in subsets(a) if len({y-x for x, y in zip(t, t[1:])}) <= 1)


def scheduled(starts, ends, profits):
    return max(sum(p for _, _, p in tasks) for tasks in subsets(list(zip(starts, ends, profits)))
               if all(b <= c or d <= a for (a, b, _), (c, d, _) in itertools.combinations(tasks, 2)))


def assignments():
    intervals = [(i, j) for i in range(4) for j in range(i+1, 5)]
    for n in range(5):
        for indices in itertools.combinations_with_replacement(intervals, n):
            yield [x for x, _ in indices], [y for _, y in indices], list(range(n, 0, -1))


def shape_paths(size, prefix=""):
    if not size:
        yield ()
        return
    for left in range(size):
        for lhs in shape_paths(left, prefix+"L"):
            for rhs in shape_paths(size-left-1, prefix+"R"):
                yield (prefix, *lhs, *rhs)


def trees():
    for n in range(8):
        for paths in shape_paths(n):
            for value in (-(2**31), 2**31-1, None):
                expected = 0
                nodes = {}
                for i, path in enumerate(paths):
                    x = value if value is not None else i-2
                    nodes[path] = SimpleNamespace(val=x, left=None, right=None)
                    if path:
                        parent = nodes[path[:-1]]
                        setattr(parent, "left" if path[-1] == "L" else "right", nodes[path])
                    if path.endswith("L") and path+"L" not in paths and path+"R" not in paths:
                        expected += x
                yield (nodes.get(""), expected)


def later_cases(check):
    signed = (-1, 0, 1)
    positions = list(itertools.product(range(3), repeat=2))
    extremes = [-2**31, -2**31+1, -100, -1, 0, 1, 100, 2**31-2, 2**31-1]
    check(303, ((a, k) for n in range(1, 8)
                for seq in itertools.combinations_with_replacement(range(1, 5), n)
                for a in (list(seq), list(reversed(seq))) for k in range(1, n+1)),
          "canPartitionKSubsets", divided)
    check(304, ((x, y) for x in set(extremes+list(range(-64, 65)))
                for y in set(extremes+list(range(-25, 26))) if y), "divide", quotient)
    check(308, arrays((-2, -1, 1, 2), 6), "asteroidCollision", asteroids)
    permutations = {n: list(map("".join, itertools.permutations("123456789"[:n]))) for n in range(1, 8)}
    check(310, ((n, k) for n in permutations for k in range(1, len(permutations[n]) + 1)),
          "getPermutation", lambda n, k: permutations[n][k-1])
    check(311, arrays(range(3), 6), "maxCoins", lambda a: burst(tuple(a)))
    check(315, locks(), "openLock", lock_distance)
    check(324, arrays(signed, 6), "findUnsortedSubarray",
          lambda a: min((j-i for i in range(len(a)+1) for j in range(i, len(a)+1)
                         if a[:i] + sorted(a[i:j]) + a[j:] == sorted(a))))
    check(327, arrays(range(3), 7), "longestMountain",
          lambda a: max((len(s) for s in spans(a) if mountain(s)), default=0))
    check(330, arrays(range(3), 7, 1), "predictTheWinner", winning)
    check(335, grids([(3,3), (3,4)], [0, 1]), "trapRainWater", trapped)
    check(339, ((n,) for n in range(1, 9)), "solveNQueens", queens)
    check(341, grids([(0,0), (1,1), (2,2), (3,3)], [0, 1]), "rotate",
          lambda a: [list(row) for row in zip(*reversed(a))], in_place=True)
    check(350, grids([(0,0), (1,1), (1,4), (4,1), (2,3), (3,3)], [0, 1]), "setZeroes", zeroed, in_place=True)
    check(352, arrays((1, 2, 10**9), 6, 1), "sumSubarrayMins",
          lambda a: sum(min(s) for s in spans(a)) % 1_000_000_007)
    check(353, (([list(p) for p in points],) for points in subsets(positions) if points), "maxPoints", collinear)
    check(373, arrays((-2_000_000_000, 0, 2_000_000_000), 6), "smallSum",
          lambda a: sum(x for x, y in itertools.combinations(a, 2) if x < y))
    check(378, ((a, b, k) for a, in arrays((0, 1), 3) for b, in arrays((0, 1), 3)
                for k in range(len(a) + len(b) + 1)), "maxNumber", lambda a, b, k: max(interleaved(a, b, k)))
    check(393, ((a, x) for a, in arrays((1, 2), 7, 1) for x in range(sum(a) + 2)), "minOperations",
          lambda a, x: min((i+len(a)-j for i in range(len(a)+1) for j in range(i, len(a)+1)
                            if sum(a[:i]) + sum(a[j:]) == x), default=-1))
    check(394, arrays(signed, 6), "canThreePartsEqualSum",
          lambda a: any(sum(a[:i]) == sum(a[i:j]) == sum(a[j:]) for i, j in itertools.combinations(range(1, len(a)), 2)))
    check(395, ((a, k) for a, in arrays((-2**31, 0, 2**31-1), 6, 1)
                for k in range(1, len(a)+1)), "medianSlidingWindow", window_medians)
    check(399, arrays(signed, 7, 1), "maxSubarraySumCircular",
          lambda a: max(sum((a+a)[i:i+j]) for i in range(len(a)) for j in range(1, len(a)+1)))
    check(415, arrays((-2**31, 0, 2**31-1), 6), "longestArithSeqLength", arithmetic)
    check(418, ((a, k) for a, in arrays((1, 3, 7), 5, 1) for k in range(1, 12)), "woodCut",
          lambda a, k: max((i for i in range(1, max(a)+1) if sum(x//i for x in a) >= k), default=0))
    check(424, arrays((0, 2, 10**8), 6, 1), "maxMinProduct", lambda a: max(min(s) * sum(s) for s in spans(a)))
    check(431, ((a, k) for a, in arrays(signed, 6) for k in range(1, 5)), "subarraysWithKDistinct",
          lambda a, k: sum(len(set(s)) == k for s in spans(a)))
    check(437, arrays(range(3), 7), "maxProfit", lambda a: profits(a, len(a), 1))
    check(448, ((a,) for a, in arrays((1,2,3), 6, 2) if len(a) % 2 == 0 and sum(a) % 2), "stoneGame", winning)
    check(449, itertools.product(range(1, 10), range(1, 10), range(21)), "canMeasureWater",
          lambda a, b, t: t <= a+b and t % math.gcd(a,b) == 0)
    check(451, (([1, *p], k) for p in subsets([2,3,5,7,11,13]) for k in range(1, len(p)*(len(p)+1)//2 + 1)),
          "kthSmallestPrimeFraction",
          lambda a, k: list(sorted(itertools.combinations(a, 2), key=lambda t: Fraction(*t))[k-1]))
    check(457, assignments(), "jobScheduling", scheduled)
    check(464, arrays((1, 2, 10**9), 6), "largestPerimeter",
          lambda a: max((sum(t) for t in itertools.combinations(a, 3) if sum(t) > 2 * max(t)), default=0))
    nearest = []
    for x in range(10001):
        nearest.append(x if list(str(x)) == sorted(str(x)) else nearest[-1])
    check(467, ((n,) for n in range(len(nearest))), "monotoneIncreasingDigits", nearest.__getitem__)
    check(473, ((n,) for n in range(1, 10)), "totalNQueens", lambda n: len(queens(n)))
    check(495, ((a, k, m) for a, in arrays((0, 2), 7, 2) for k in range(1, len(a))
                for m in range(1, len(a)-k+1)), "maxSumTwoNoOverlap",
          lambda a, k, m: max(sum(a[i:i+k]) + sum(a[j:j+m]) for i in range(len(a)-k+1)
                              for j in range(len(a)-m+1) if i+k <= j or j+m <= i))
    check(500, trees(), "sumOfLeftLeaves", lambda root, expected: expected, arguments=lambda t: t[:1])



def command_sequences(actions, length):
    for seq in itertools.product(actions, repeat=length):
        yield " ".join(seq).split()


def queue_result(size, operations):
    out, q = [], []
    tokens = iter(operations)
    for command in tokens:
        if command == "enQueue":
            value = next(tokens)
            ok = len(q) < size
            if ok:
                q.append(value)
            out.append(str(ok).lower())
        elif command == "deQueue":
            out.append(str(bool(q)).lower())
            if q:
                q.pop(0)
        else:
            out.append({"Front": q[0] if q else "-1", "Rear": q[-1] if q else "-1",
                        "isEmpty": str(not q).lower(), "isFull": str(len(q) == size).lower()}[command])
    return out


def skiplist_result(operations):
    tokens = iter(operations)
    values = collections.Counter()
    out = []
    for action in tokens:
        key = next(tokens)
        if action == "add":
            next(tokens)
            values[key] += 1
        else:
            out.append(str(values[key] > 0).lower())
            if action == "erase" and values[key]:
                values[key] -= 1
    return out


def comments():
    parts = ["x", "  ", "/*a*/", "/*\nx//\n*/", "//x\n", "/*//*/", "+", "\n"]
    for seq in itertools.product(parts, repeat=3):
        yield (("a"+"".join(seq)+"b").split("\n"),)
    yield (["a/*/b", "*/z", "/*a*//*b*/x", "   "],)
    yield (["/*x", "x", "y*/", "z///*"],)


def exam_inputs():
    for names in (["Ann","Ben"], ["Li","Li"]):
        pairs = list(itertools.product(["7", "2"], ["Art", "PE", "art"]))
        for n in range(4):
            for records in itertools.product(pairs, repeat=n):
                yield [7, 2], names, ["PE", "art", "Art"], [x for pair in records for x in pair]


def exam_counts(ids, names, subjects, records):
    pairs = list(zip(records[::2], records[1::2]))
    return [f"{i} {name} {subject} {pairs.count((str(i), subject))}"
            for i, name in sorted(zip(ids, names)) for subject in sorted(subjects)]


def erase_equal(t, k):
    pattern = re.compile(r"(.)\1{" + str(k-1) + "}")
    while (m := pattern.search(t)):
        t = t[:m.start()] + t[m.end():]
    return t


def palindrome_cuts(text):
    if not text:
        return 0
    for k in range(len(text)):
        for cuts in itertools.combinations(range(1, len(text)), k):
            parts = [text[i:j] for i, j in zip((0, *cuts), (*cuts, len(text)))]
            if all(p == p[::-1] for p in parts):
                return k


def clock_difference(times):
    mins = [int(t[:2]) * 60 + int(t[3:]) for t in times]
    return min(min(abs(x-y), 1440-abs(x-y)) for x,y in itertools.combinations(mins, 2))


def robot(a):
    rows, cols = len(a), len(a[0])
    for down in itertools.combinations(range(rows+cols-2), rows-1):
        path = [[0, 0]]
        i = j = 0
        for step in range(rows+cols-2):
            if step in down:
                i += 1
            else:
                j += 1
            path.append([i, j])
        if not any(a[r][c] for r,c in path):
            return path
    return []


def jagged():
    for n in range(5):
        for sizes in itertools.product(range(1,5), repeat=n):
            yield ([[10*i+j for j in range(m)] for i,m in enumerate(sizes)],)


def path_values(node, key=""):
    if node is None:
        return {}
    return {key: node.val, **path_values(node.left, key+"L"), **path_values(node.right, key+"R")}


def leaves_to_prune():
    for node, _ in trees():
        if node is None or node.val == -2:
            yield node, 0
        elif node.val < 0:
            # Removing all equal leaves must keep pruning up to the root.
            pending = [node]
            while pending:
                n = pending.pop()
                n.val = 2
                pending.extend(c for c in (n.left, n.right) if c is not None)
            yield node, 2


def remove_leaves(root, value):
    left = path_values(root)
    while True:
        leaves = [k for k in left if left[k] == value and k+"L" not in left and k+"R" not in left]
        if not leaves:
            return left
        for k in leaves:
            del left[k]


def editing(a, b):
    if len(a) == len(b):
        return sum(x != y for x,y in zip(a,b)) <= 1
    if len(a) < len(b):
        a, b = b, a
    return any(a[:i] + a[i+1:] == b for i in range(len(a)))


def max_queue(ops):
    data = []
    tokens = iter(ops)
    answer = []
    for command in tokens:
        if command == 'push_back':
            data.append(int(next(tokens)))
        elif command == 'pop_front':
            answer.append(data.pop(0) if data else -1)
        else:
            answer.append(max(data, default=-1))
    return answer


def forests():
    yield (None,)
    # Each child chooses one earlier parent. Try unique and repeated values.
    for size in range(1, 8):
        for parents in itertools.product(*(range(i) for i in range(1, size))):
            for repeated in (False, True):
                nodes = [SimpleNamespace(val=-1 if repeated else x-2, children=[]) for x in range(size)]
                for i, parent in enumerate(parents, 1):
                    nodes[parent].children.append(nodes[i])
                yield (nodes[0],)


def nary_tuple(root):
    return None if root is None else (root.val, tuple(map(nary_tuple, root.children)))


def more_cases(check):
    check(200, ((a, list(range(1, sum(a)+1))) for a, in arrays(range(1, 4), 5, 1)), "pickIndex",
          lambda a, tickets: [i for i, count in enumerate(a) for _ in range(count)])
    addresses = [0, 1, 127, 254, 255, 256, 65535, 65536, 2**24, 2**31, 2**32-2, 2**32-1]
    check(247, ((str(ipaddress.IPv4Address(x)), y) for x in addresses for y in addresses), "convertIP",
          lambda a, b: [str(int(ipaddress.IPv4Address(a))), str(ipaddress.IPv4Address(b))])
    ring = ["enQueue 3", "enQueue -2", "Front", "Rear", "isEmpty", "isFull", "deQueue"]
    check(250, ((cap, ops) for cap in (1, 2, 3) for ops in command_sequences(ring, 4)), "simulate", queue_result)
    check(290, arrays((-2**31, -2, 0, 2**31-1), 5), "sortArray", sorted)
    levels = ["add 0 1", "add 0 6", "add -1 2", "search 0", "erase 0", "erase -1", "search -1"]
    check(343, ((ops,) for ops in command_sequences(levels, 4)), "runSkiplist", skiplist_result)
    check(362, ((a, h) for a, in arrays((1, 3, 8), 4, 1) for h in range(len(a), sum(a)+2)), "minEatingSpeed",
          lambda a, h: next(s for s in range(1, max(a)+1) if sum(math.ceil(x/s) for x in a) <= h))
    binary = [f"{x:b}" for x in [*range(32), 2**31, 2**63, 2**64-1]]
    check(369, itertools.product(binary, repeat=2), "addBinary", lambda x,y: f"{int(x,2)+int(y,2):b}")
    signed = [-2**31, -2**31+1, *range(-128,129), 2**31-2, 2**31-1]
    check(372, ((n,) for n in signed), "toHex", lambda n: f"{n % 2**32:x}")
    check(381, comments(), "removeComments",
          lambda src: [s for s in re.sub(r"//[^\n]*|/\*.*?\*/", "", "\n".join(src), flags=re.S).split("\n") if s])
    check(388, itertools.product(signed[::4] + [2**31-1, -(2**31), -1, 0, 1], repeat=2), "add",
          lambda a, b: (a + b + 2**31) % 2**32 - 2**31)
    check(400, ((list(a), t) for a in subsets(list(range(-4,5))) for t in range(-5,6)), "searchInsert",
          lambda a, t: sum(x < t for x in a))
    check(421, exam_inputs(), "studentExams", exam_counts)
    check(475, ((list(a),) for a in subsets(["a", "b", "ba", "aba", "aba", "cba", "baba"])), "minimumLengthEncoding",
          lambda a: sum(len(s)+1 for s in set(a) if not any(y != s and y.endswith(s) for y in a)))
    check(476, ((s, k) for s in words("ab", 8) for k in range(2, 6)), "removeDuplicates", erase_equal)
    check(477, (("%20".join(tokens),) for tokens in itertools.product(["a", "", "b", "%2F"], repeat=5)),
          "reverseWords", lambda s: "%20".join(t for t in reversed(s.split("%20")) if t))
    check(478, ((s,) for s in words("abc", 6)), "minCut", palindrome_cuts)
    check(479, itertools.product(words("ab", 5), words("xy", 5)), "isIsomorphic",
          lambda a,b: len(a) == len(b) and len(set(a)) == len(set(b)) == len(set(zip(a,b))))
    check(480, ((s,) for s in words("abc", 7)), "firstUniqChar",
          lambda s: next((i for i,c in enumerate(s) if s.count(c) == 1), -1))
    times = ["00:00","00:01","06:24","12:00","22:59","23:58","23:59"]
    check(481, ((list(a),) for n in range(2, 6) for a in itertools.combinations_with_replacement(times, n)),
          "findMinDifference", clock_difference)
    check(482, ((a, b) for a, in grids([(2,2)], [-1,0,1]) for b, in grids([(2,2)], [-1,0,1])), "multiply",
          lambda a,b: [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a])
    check(483, arrays((1,2,3), 6), "makesquare", lambda a: len(a)>=4 and divided(a,4))
    check(484, itertools.product(words("ab", 5), words("ab", 5)), "rotateString",
          lambda a,b: len(a) == len(b) and b in a+a)
    check(485, grids([(1,1), (2,3), (3,2), (3,3)], [0, 1]), "pathWithObstacles", robot)
    check(486, jagged(), "findDiagonalOrder",
          lambda a: [v for _, _, v in sorted((i+j, j, v) for i,row in enumerate(a) for j,v in enumerate(row))])
    check(487, ((a,t) for a, in arrays((-1,0,1), 5) for t in (-1,0,1)), "removeElement",
          lambda a,t: sorted(x for x in a if x != t), in_place="prefix")
    check(488, leaves_to_prune(),
          "removeLeafNodes", remove_leaves, normalize=path_values)
    check(489, itertools.product(words("a中",5), words("a中",5)), "oneEditAway", editing)
    check(490, ((a, [[i,j] for i in range(len(a)) for j in range(i,len(a))])
                for a, in arrays((-10**6, 0, 10**6), 6, 1)), "sumRanges",
          lambda a,queries: [sum(a[i:j+1]) for i,j in queries])
    # Classify structural UTF-8 only. The problem permits overlong encodings.
    pattern = re.compile(rb"(?:[\x00-\x7f]|[\xc0-\xdf][\x80-\xbf]|[\xe0-\xef][\x80-\xbf]{2}|[\xf0-\xf7][\x80-\xbf]{3})*")
    sequence = itertools.chain(arrays(range(256), 1), arrays([0,127,128,191,192,224,240,248], 4, 2))
    check(491, sequence, "validUtf8", lambda a: pattern.fullmatch(bytes(a)) is not None)
    scalars = [*range(33), 63, 127, 1024, 32768, 46340]
    check(492, itertools.product(scalars, repeat=2), "multiply", lambda a,b: a*b)
    def bottom_left(tree):
        nodes = path_values(tree)
        return nodes[min(nodes, key=lambda k: (-len(k), k))]

    check(493, ((tree,) for tree, _ in trees() if tree), "findBottomLeftValue", bottom_left)
    check(496, ((x % 2**32,) for x in signed + [1<<i for i in range(32)]), "hammingWeight", int.bit_count)
    actions = ["push_back 3", "push_back -2", "max_value", "pop_front"]
    check(497, ((ops,) for ops in command_sequences(actions, 6)), "maxQueue", max_queue)
    check(498, forests(), "roundTrip", nary_tuple, normalize=nary_tuple)
    check(499, ((s,) for s in words("a 中", 7)), "reverseWords", lambda a: " ".join(a.split()[::-1]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zip", type=Path, default=ROOT / "dist/AlgoStudio-Exercises.zip")
    parser.add_argument("--only", type=int, nargs="+", help="Run just the listed CodeTop ranks")
    args = parser.parse_args()
    print("rank\tinputs\tsolutions\texecutions\tstatus")
    wanted = set(args.only or [])
    summaries = {}
    with zipfile.ZipFile(args.zip) as pack:
        def check(rank, *pos, **kwargs):
            if wanted and rank not in wanted:
                return
            if rank in summaries:
                raise ValueError(f"Duplicate test for {rank}")
            summaries[rank] = compare(pack, rank, *pos, **kwargs)

        early_cases(check)
        check(165, matrices(), "searchMatrix", lambda a, t: any(t in row for row in a))
        check(263, two(), "twoSum", ordered)
        check(300, rotations(), "search", linear)
        check(301, mountains(), "findInMountainArray", linear)
        check(390, strings(), "characterReplacement", best_window)
        check(494, graphs(), "isBipartite", colorable)
        later_cases(check)
        more_cases(check)
        ranks_001_050.cases(check)
        ranks_051_100.cases(check)
        ranks_101_150.cases(check)
        ranks_151_200.cases(check)
        ranks_201_250.cases(check)
        ranks_251_300.cases(check)
        ranks_301_350.cases(check)
        ranks_351_400.cases(check)
        ranks_401_450.cases(check)
        ranks_451_500.cases(check)
        # Each expansion range has independent references for exactly its own ranks.
        receipt = ROOT / "tools/installer/catalog.properties"
        parts = dict(line.split("=", 1) for line in receipt.read_text("ascii").splitlines())["parts"]
        for part in parts.split(","):
            match = re.fullmatch(r"codetop(\d+)-(\d+)\.tsv", part)
            if not match or int(match[1]) <= 500:
                continue
            start, end = int(match[1]), int(match[2])
            if wanted and wanted.isdisjoint(range(start, end + 1)):
                continue
            previous = set(summaries)
            import_module(f"references.ranks_{start}_{end}").cases(check)
            expected = set(range(start, end + 1))
            if set(summaries) - previous != (expected & wanted if wanted else expected):
                raise ValueError(f"Reference coverage mismatch in {part}")
    required = wanted or {int(line.split("\t")[0]) for line in
                          (RESOURCES / "solutions.tsv").read_text(encoding="utf8").splitlines()}
    if required != summaries.keys():
        raise ValueError(f"Ranks without reference checks: {sorted(required - summaries.keys())}")
    for rank in sorted(summaries):
        print(summaries[rank])
