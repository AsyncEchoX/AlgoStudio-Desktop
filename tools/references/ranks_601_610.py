"""Independent checks for CodeTop ranks 601–610."""


def ranks_601_605_606_608(check):
    from itertools import combinations, product
    from math import isclose
    from fractions import Fraction
    from .support import arrays, words, subsets


    def ugly(x):
        for p in (2,3,5):
            while x % p == 0:
                x //= p
        return x == 1


    def averages(a, k):
        best = 0
        for cuts in subsets(range(1,len(a))):
            if len(cuts) < k:
                bounds = (0,*cuts,len(a))
                score = sum(Fraction(sum(a[i:j]),j-i) for i,j in zip(bounds,bounds[1:]))
                best = max(best,score)
        return float(best)


    def deletions(a,b):
        common = set(subsets(a)) & set(subsets(b))
        return len(a)+len(b)-2*max(map(len,common))

    seq = [n for n in range(1,10001) if ugly(n)]
    check(601, ((n,) for n in range(1,min(180,len(seq))+1)), "nthUglyNumber", lambda n:seq[n-1])
    check(605, product(range(2,10),range(1,61)), "combinationSum3",
          lambda k,n:[list(s) for s in combinations(range(1,10),k) if sum(s)==n])
    check(606, ((a,k) for a, in arrays((1,2,7),5,1) for k in range(1,len(a)+1)), "largestSumOfAverages",
          averages, equivalent=lambda a,b:isclose(a,b,rel_tol=1e-12,abs_tol=1e-12))
    check(608, product(words("ab",5,1),repeat=2), "minDistance", deletions)


def ranks_602_604_609(check):
    import random
    rng = random.Random(601)
    import itertools
    def car(a, k):
        events = sorted(e for p, b, t in a for e in [(b, p), (t, -p)])
        return max(itertools.accumulate(p for _, p in events)) <= k
    check(602, (([[rng.randint(1, 7), *sorted(rng.sample(range(12), 2))] for _ in range(rng.randint(1, 8))], rng.randint(1, 24)) for _ in range(85)), "carPooling", car)
    goal = (1, 2, 3, 4, 5, 0)
    dist = {goal: 0}
    states = [goal]
    for state in states:
        i = state.index(0)
        for j in range(6):
            if abs(i // 3 - j // 3) + abs(i % 3 - j % 3) != 1:
                continue
            child = list(state)
            child[i], child[j] = child[j], child[i]
            t = tuple(child)
            if t not in dist:
                dist[t] = dist[state] + 1
                states.append(t)
    check(604, (([list(s[:3]), list(s[3:])],) for s in itertools.permutations(range(6))), "slidingPuzzle", lambda a: dist.get(tuple(a[0] + a[1]), -1))
    def word():
        return "".join(rng.choices("abc", k=rng.randint(1, 8)))
    def count(s, words):
        found = {"".join(x) for k in range(len(s) + 1) for x in itertools.combinations(s, k)}
        return sum(w in found for w in words)
    check(609, ((word(), [word() for _ in range(12)]) for _ in range(72)), "numMatchingSubseq", count)


def ranks_603_607_610(check):
    import itertools
    from .support import search_trees, paths, words
    check(603, ((t,k) for t in search_trees(6) for k in range(-5,9)), "findTarget",
          lambda t,k:any(x+y==k for x,y in itertools.combinations(paths(t).values(),2)))
    def reverse(s,k):
        return "".join(s[i:i+k][::-1]+s[i+k:i+2*k] for i in range(0,len(s),2*k))
    check(607, itertools.product(words("ab",8,1),range(1,10)), "reverseStr", reverse)
    def simulate(ops):
        seen=set()
        out=[]
        for op,key in ops:
            if op==0:
                out.append(int(key in seen))
            elif op==1:
                seen.add(key)
            else:
                seen.discard(key)
        return out
    import random
    rng=random.Random(610)
    check(610, (([(rng.randrange(3), rng.choice([0,17,34,1000000])) for _ in range(rng.randint(1,16))],)
                for _ in range(120)), "simulate", simulate)


def cases(check):
    ranks_601_605_606_608(check)
    ranks_602_604_609(check)
    ranks_603_607_610(check)
