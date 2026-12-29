"""Additional checks for CodeTop 101 through 150."""
from collections import Counter
import ipaddress
import itertools as it
import math

from .support import (SIGNED, arrays, digraphs, frequency, linked, matrices, nodes, operations,
                     paths, rotate, search_trees, shortest_jumps, stack_sequences, subsets,
                     traverse, trees, valid_order, values, words)


def addresses():
    for parts in it.product(("0", "23", "01", "255", "256", "1x", "1 ", ""), repeat=4):
        yield (".".join(parts),)
    for slot in range(8):
        for part in ("0", "0000", "BeEf", "00001", "fg", "-1", "", "abcd", " "):
            parts = ["1"]*8
            parts[slot] = part
            yield (":".join(parts),)
    for value in ("::", "2001:db8::1", "1.2.3.4:5", "::ffff:192.0.2.128", "12.34", ""):
        yield (value,)


def address(s):
    if "::" in s or (":" in s and "." in s):
        return "Neither"
    try:
        return "IPv" + str(ipaddress.ip_address(s).version)
    except ValueError:
        return "Neither"


def possible_words(board):
    cells = {(i, j): c for i, row in enumerate(board) for j, c in enumerate(row)}
    found = {""}
    for size in range(1, len(cells) + 1):
        for order in it.permutations(cells, size):
            if all(abs(i - x) + abs(j - y) == 1 for (i, j), (x, y) in it.pairwise(order)):
                found.add("".join(cells[p] for p in order))
    return found


def grids():
    for board, in it.chain([([],)], matrices(((1, 1), (2, 2)), "ab")):
        found = possible_words(board)
        for text in words("ab", 5):
            yield board, text, text in found


def random_chain(t):
    head = linked(t[0])
    items = nodes(head)
    for item, idx in zip(items, t[1]):
        item.random = items[idx] if idx >= 0 else None
    return head,


def copy_check(result, data):
    originals, copies = nodes(data[0]), nodes(result)
    if {id(n) for n in originals} & {id(n) for n in copies}:
        raise AssertionError("List copy retained original nodes")
    def links(items):
        return tuple((n.val, items.index(n.random) if n.random is not None else -1) for n in items)
    if links(originals) != links(copies):
        raise AssertionError("Source and copy differ after copying")
    return links(copies)


def expressions():
    for a, b, c, x, y in it.product((0, 1, 12), (0, 1, 23), (0, 2, 9), (-1, 1), (-1, 1)):
        sx, sy = ("+" if z > 0 else "-" for z in (x, y))
        yield f"{a}{sx}({b} {sy} {c})", a + x*(b + y*c)
        yield f"-({a}{sx}{b}){sy}{c}", -(a + x*b) + y*c
        yield f"{a} {sx} (-{b}{sy}{c})", a + x*(-b + y*c)


def cache(cap, ops, *, lfu=True):
    present, hits, last = {}, Counter(), {}
    out = []
    for i, (op, k, v) in enumerate(ops):
        if not op:
            out.append(present.get(k, -1))
            if k not in present:
                continue
        elif not cap:
            continue
        else:
            if k not in present and len(present) == cap:
                victim = min(present, key=lambda j: (hits[j] if lfu else 0, last[j]))
                del present[victim], hits[victim], last[victim]
            present[k] = v
        hits[k] += 1
        last[k] = i
    return out


def subtree(root, pattern, *, partial):
    if pattern is None:
        return not partial
    wanted = paths(pattern)
    for n in traverse(root):
        found = paths(n)
        if (wanted.items() <= found.items() if partial else wanted == found):
            return True
    return False


def matrix_queries():
    yield [], 0
    for a in it.combinations_with_replacement(range(-2, 3), 4):
        if a[1] < a[2]:
            for t in range(-3, 4):
                yield [list(a[:2]), list(a[2:])], t


def longest(grid):
    best = 0
    frontier = [(i, j) for i, r in enumerate(grid) for j in range(len(r))]
    while frontier:
        best += 1
        frontier = [(x, y) for i, j in frontier for x, y in ((i, j - 1), (i, j + 1), (i - 1, j), (i + 1, j))
                    if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and grid[x][y] > grid[i][j]]
    return best


def commands(ops):
    q, out = [], []
    stream = iter(ops)
    for op in stream:
        if op == "push":
            q.append(next(stream))
        else:
            out.append(str(not q).lower() if op == "empty" else q.pop(0) if op == "pop" else q[0])
    return out


def change(s, coins):
    return sum(sum(a*b for a, b in zip(coins, counts)) == s
               for counts in it.product(*(range(s//a + 1) for a in coins)))


def diagonal(grid):
    items = [(i + j, i if (i + j)%2 else -i, val) for i, row in enumerate(grid) for j, val in enumerate(row)]
    return [val for _, _, val in sorted(items)]


def odd_even(a):
    x = [0]*len(a)
    x[::2], x[1::2] = sorted(a[::2]), sorted(a[1::2], reverse=True)
    return linked(x),


def flat_result(root):
    out = []
    while root is not None:
        if root.left is not None or len(out) > 20:
            raise AssertionError("Invalid flattened structure")
        out.append(root.val)
        root = root.right
    return out


def circle(head):
    out = []
    if head is not None:
        p = head
        while True:
            if len(out) > 20 or p.right.left is not p or p.left.right is not p:
                raise AssertionError("Invalid ring links")
            out.append(p.val)
            p = p.right
            if p is head:
                break
    return out


def complete(root):
    positions = {int("1" + k.replace("L", "0").replace("R", "1"), 2) for k in paths(root)}
    return positions == set(range(1, len(positions) + 1))


def sweets(a):
    need = [1] * len(a)
    for i in sorted(range(len(a)), key=a.__getitem__):
        for j in (i - 1, i + 1):
            if 0 <= j < len(a) and a[j] < a[i]:
                need[i] = max(need[i], 1 + need[j])
    return sum(need)


def reverse_num(x):
    y = int(str(abs(x))[::-1]) * (-1 if x < 0 else 1)
    return y if -2**31 <= y < 2**31 else 0


def palindrome(s):
    plain = "".join(x.lower() for x in s if x.isalnum())
    return plain == plain[::-1]


def trie(ops):
    known, out = set(), []
    for op in ops:
        if op[0] == "+":
            known.add(op[1:])
        else:
            out.append(op[1:] in known if op[0] == "?" else any(t.startswith(op[1:]) for t in known))
    return out


def spiral(n):
    square = [[0]*n for _ in range(n)]
    i, j, di, dj = 0, 0, 0, 1
    for label in range(1, n*n + 1):
        square[i][j] = label
        if not (0 <= i + di < n and 0 <= j + dj < n) or square[i + di][j + dj]:
            di, dj = dj, -di
        i, j = i + di, j + dj
    return square


def updated(read):
    def observe(result, args):
        value = read(args[0])
        if result is not None and result != value:
            raise AssertionError("Returned values do not reflect the updated structure")
        return value
    return observe


def cases(check):
    check(102, arrays(stop=6), "sortArray|heapSort", sorted)
    check(103, addresses(), "validIPAddress", address)
    check(104, grids(), "exist", lambda a, w, ok: ok, arguments=lambda t:t[:2])
    check(105, ((t,) for t in trees(5, alphabet=SIGNED[:2])), "roundTrip", paths, normalize=paths)
    check(107, ((rotate(a, k),) for n in range(1, 7) for a in it.combinations(range(-4, 4), n)
                for k in range(n)), "findMin", min, arguments=lambda t:(list(t[0]),))
    check(108, ((list(range(n)), p) for n in range(5) for p in it.product(range(-1, n), repeat=n)),
          "copyRandomList", lambda a, p: tuple(zip(a, p)), arguments=random_chain, observe=copy_check)
    check(109, expressions(), "calculate", lambda s, y:y, arguments=lambda t:t[:1])
    ops = ([1, 1, 2], [1, 2, 3], [1, 3, 5], [1, 1, 4], [0, 1, 0], [0, 2, 0])
    check(111, ((c, list(cmds)) for c in range(3) for cmds in operations(ops, 4)), "simulate", cache)
    check(113, it.product(trees(3, alphabet=(0, 1)), trees(2, alphabet=(0, 1))), "isSubStructure",
          lambda t, p:subtree(t, p, partial=True))
    check(116, ((a, t) for a, in arrays((-2, 0, 2), 5, 3) for t in (-3, 0, 1, 4)), "threeSumClosest",
          lambda a, t: min(map(sum, it.combinations(a, 3)), key=lambda x:(abs(x - t), x)))
    check(117, ((a, t) for a, in arrays((1, 2, 3), 5) for t in (0, 3, 4, 6)), "combinationSum2",
          lambda a, t: sorted({tuple(sorted(b)) for b in subsets(a) if sum(b) == t}), normalize=lambda r:list(map(tuple, r)))
    check(119, ((list(t),) for a in (-2**31, 2**31 - 1, 0) for t in set(it.permutations([a, 4, 4, -1, -1]))),
          "singleNumber", lambda a: next(k for k, v in Counter(a).items() if v == 1))
    check(120, ((list(range(n)), k) for n in range(9) for k in (*range(12), 10**8)),
          "rotateRight", rotate, arguments=lambda t:(linked(t[0]), t[1]), normalize=values)
    check(121, arrays(stop=6), "sortArray|mergeSort", sorted)
    check(122, matrix_queries(), "searchMatrix", lambda a, t:any(t in row for row in a))
    check(123, matrices(), "longestIncreasingPath", longest)
    check(124, arrays(range(3), 6), "sortColors", sorted, observe=updated(list))
    valid = ((a,) for n in range(6) for a, in arrays(range(1, n + 1), n, n) if max(Counter(a).values(), default=0) <= 2)
    ops = stack_sequences([("push", "2"), ("push", "-1")], [("peek",)], [("pop",)], [("empty",)], 5)
    check(125, ((x,) for x in ops), "simulate", commands)
    check(126, valid, "findDuplicates", lambda a:[v for i, v in enumerate(a) if v in a[:i]])
    check(127, ((amt, list(c)) for amt in range(12) for c in subsets(range(1, 6))), "change", change,
          adapt=lambda name, t:t[::-1] if name == "coin-count-table" else t)
    check(128, matrices(), "findDiagonalOrder", diagonal)
    check(129, arrays(stop=6), "sortOddEven", sorted, arguments=lambda t:odd_even(t[0]), normalize=values)
    check(130, digraphs(), "hasCycle", lambda n, e: not any(valid_order(n, e)))
    check(131, ((a, k) for a, in arrays() for k in range(len(set(a)) + 1)), "topKFrequent",
          lambda a, k:frequency(a)[:k])
    check(132, ((t,) for t in trees(6)), "flatten", lambda t:list(paths(t).values()), observe=updated(flat_result))
    check(133, ((sorted(a),) for a, in arrays()), "removeDuplicates", lambda a:sorted(set(a)), in_place="prefix")
    check(134, ((t,) for t in search_trees(6, 1)), "treeToDoublyList", lambda t:sorted(paths(t).values()), normalize=circle)
    check(135, ((t,) for t in trees(7, 1)), "isCompleteTree", complete)
    check(136, arrays(stop=6), "candy", sweets)
    extremes = (-2**31, 2**31 - 1, 1463847412, -1463847412, 1534236469, 1563847412, -2147483412)
    check(137, ((x,) for x in (*range(-1000, 1001, 3), *extremes)), "reverse", reverse_num)
    check(138, ((s,) for s in words("Aa0! ", 4)), "isPalindrome", palindrome)
    check(139, it.product(trees(3, alphabet=(0, 1)), trees(2, 1, (0, 1))), "isSubtree",
          lambda t, p:subtree(t, p, partial=False))
    moves = ("+ab", "+b", "?a", "?b", "?ab", "^b", "^a")
    check(140, ((list(ops),) for ops in operations(moves, 4)), "apply|runCommands", trie)
    check(142, ((x, n) for x in (-2., -0.5, 0., 1., 1.125, 2.1) for n in range(-15, 16) if x or n > 0),
          "myPow", lambda x, n:x**n, equivalent=lambda a, b:math.isclose(a, b, rel_tol=1e-12))
    check(143, arrays(range(3), 6), "rob", lambda a:max(sum(a[j] for j in s) for s in subsets(range(len(a)))
          if len(a) == 1 or all((i + 1)%len(a) not in s for i in s)))
    check(145, ((i,) for i in range(1, 9)), "generateMatrix", spiral)
    check(146, ((t,) for t in trees(6)), "postorderTraversal", lambda t:[p.val for p in traverse(t, "LRN")])
    check(147, arrays(range(4), 5), "jump", shortest_jumps)
    check(148, it.product((0, 8, 9, 12, 99, 989), (0, 1, 3, 45, 99, 999)), "addTwoNumbers",
          lambda a, b:list(map(int, str(a + b))), arguments=lambda t:tuple(linked(list(map(int, str(x)))) for x in t),
          normalize=values)
    check(150, ((a, k) for a, in arrays() for k in range(len(a) + 1)), "smallestK",
          lambda a, k:sorted(a)[:k], normalize=sorted)
