"""Independent checks for CodeTop ranks 591–600."""


def ranks_591_592_593_597(check):
    import itertools
    from .support import arrays, linked, shapes

    def next_value(a, i):
        return next((x for x in a[i+1:] if x>a[i]), None)

    check(591, arrays((1,2,3),7), "nextLargerNodes",
          lambda a:[next_value(a,i) or 0 for i in range(len(a))],
          arguments=lambda t:(linked(t[0]),))

    def bracket_tree(shape):
        if not shape:
            return "",0
        a,x = bracket_tree(shape[0])
        b,y = bracket_tree(shape[1])
        return "("+a+")"+b, max(1,2*x)+y

    check(592, (bracket_tree(shape) for n in range(1,9) for shape in shapes(n)),
          "scoreOfParentheses", lambda s,score:score, arguments=lambda t:t[:1])

    def queries():
        for a in itertools.permutations([0,-1,2,3,5]):
            for k in range(6):
                yield list(a[:k][::-1]), list(a)

    def solve(q,a):
        out = []
        for x in q:
            y = next_value(a, a.index(x))
            out.append(y if y is not None else -1)
        return out

    check(593, queries(), "nextGreaterElement", solve)

    def expressions():
        small = [('t',True), ('f',False)]
        for args in itertools.product(small[:],repeat=2):
            for op,fn in [('&',all),('|',any)]:
                small.append((op+'('+','.join(x for x,_ in args)+')',fn(v for _,v in args)))
        for expr,v in small:
            yield expr,v
            yield '!('+expr+')',not v
        for args in itertools.product(small,repeat=3):
            for op,fn in [('&',all),('|',any)]:
                yield op+'('+','.join(x for x,_ in args)+')', fn(v for _,v in args)

    check(597, expressions(), "parseBoolExpr", lambda s,v:v, arguments=lambda t:t[:1])


def ranks_594_595_596(check):
    from itertools import combinations, product


    def matrices():
        for m, n in product(range(1, 4), repeat=2):
            for bits in product((0, 1), repeat=m*n):
                yield ([list(bits[i*n:(i+1)*n]) for i in range(m)],)


    def full_squares(matrix):
        m, n = len(matrix), len(matrix[0])
        return sum(all(matrix[x][y] for x in range(r,r+side) for y in range(c,c+side))
                   for side in range(1,min(m,n)+1)
                   for r in range(m-side+1) for c in range(n-side+1))


    def max_pair(words):
        return max((len(a)*len(b) for a,b in combinations(words,2) if set(a).isdisjoint(b)), default=0)

    check(594, matrices(), "countSquares", full_squares)
    sequence = "".join(map(str,range(1500)))
    check(595, ((i,) for i in range(len(sequence))), "findNthDigit", lambda i:int(sequence[i]))
    choices = ("a","abc","aa","bc","zz","c","caa")
    check(596, ((list(a),) for n in range(2,5) for a in product(choices,repeat=n)), "maxProduct", max_pair)


def ranks_598_599_600(check):
    from itertools import combinations, product

    def components(land):
        pending = set(land)
        total = 0
        while pending:
            stack = [pending.pop()]
            total += 1
            while stack:
                r, c = stack.pop()
                for p in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
                    if p in pending:
                        pending.remove(p)
                        stack.append(p)
        return total

    def cells(a, val):
        return {(r, c) for r, row in enumerate(a) for c, x in enumerate(row) if x == val}

    def islands():
        for n in (2, 3):
            for bits in product((0, 1), repeat=n*n):
                a = [list(bits[i:i+n]) for i in range(0, n*n, n)]
                if components(cells(a, 1)) == 2:
                    yield (a,)

    def bridge(a):
        water, land = cells(a, 0), cells(a, 1)
        return next(n for n in range(1, len(water)+1) for subset in combinations(water, n)
                    if components(land.union(subset)) == 1)

    check(598, islands(), "shortestBridge", bridge)

    def flow(a):
        m, n = len(a), len(a[0])
        flags = {(r, c): int(r == 0 or c == 0) + 2*int(r == m-1 or c == n-1)
                 for r in range(m) for c in range(n)}
        for _ in range(m*n):
            for r, c in flags:
                for p in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
                    if p in flags and a[r][c] >= a[p[0]][p[1]]:
                        flags[r, c] |= flags[p]
        return [list(p) for p, v in flags.items() if v == 3]

    check(599, (([list(bits[:3]), list(bits[3:])],) for bits in product(range(3), repeat=6)),
          "pacificAtlantic", flow)

    def communities():
        for n in range(1, 5):
            edges = [(i, j) for i in range(1, n+1) for j in range(1, n+1) if i != j]
            for bits in product((0, 1), repeat=len(edges)):
                yield n, [list(e) for e, use in zip(edges, bits) if use]

    def judge(n, trust):
        return next((j for j in range(1, n+1)
                     if all(u != j for u, _ in trust)
                     and all(i == j or [i, j] in trust for i in range(1, n+1))), -1)

    check(600, communities(), "findJudge", judge)


def cases(check):
    ranks_591_592_593_597(check)
    ranks_594_595_596(check)
    ranks_598_599_600(check)
