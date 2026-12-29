"""Independent checks for CodeTop ranks 851–860."""


def ranks_851_853_858_859(check):
    from .support import arrays,spans
    from itertools import product,combinations
    def distances(a,b):
        return max(abs(a[i]-a[j])+abs(b[i]-b[j])+abs(i-j) for i,j in combinations(range(len(a)),2))
    check(851,((a,b) for a, in arrays((-1,2),5,2) for b, in arrays((0,3),len(a),len(a))),"maxAbsValExpr",distances)
    def segments(a,k):
        parts=[(i,j) for i in range(len(a)) for j in range(i+1,len(a)+1) if sum(a[i:j])==k]
        return min((j-i+y-x for (i,j),(x,y) in combinations(parts,2) if j<=x),default=-1)
    check(853,((a,k) for a, in arrays((1,2,3),6,1) for k in range(1,7)),"minSumOfLengths",segments)
    from collections import Counter
    counts=Counter()
    value=1
    for i in range(1200):
        value*=max(i,1)
        s=str(value)
        counts[len(s)-len(s.rstrip("0"))]+=1
    check(858,((k,) for k in range(251)),"preimageSizeFZF",lambda k:counts[k])
    def complement(a,limit):
        return min(sum(x!=y for x,y in zip(a,b)) for b in product(range(1,limit+1),repeat=len(a))
                   if len(set(x+y for x,y in zip(b,reversed(b))))==1)
    check(859,((a,L) for L in (1,2,3,4) for n in (2,4) for a, in arrays(range(1,L+1),n,n)),"minMoves",complement)


def ranks_852_855_856(check):
    import itertools as it
    from .support import words,stack_sequences
    from .ranks_101_150 import commands
    ops=stack_sequences([("push","3"),("push","-2")],[("peek",)],[("pop",)],[("empty",)],5)
    check(852,((a,) for a in ops),"simulate",commands)
    def clean(s):
        prev=None
        while prev!=s:
            prev=s
            for c in "aAbB":
                s=s.replace(c+c.swapcase(),"")
        return s
    check(855,((s,) for s in words("aAbB",5,1)),"makeGood",clean)
    check(856,((list(a),t) for n in range(6) for a in it.product(["","a","c"], repeat=n) if sorted(filter(bool,a))==list(filter(bool,a)) for t in "abc"),"findString",lambda a,t:a.index(t) if t in a else -1)


def ranks_854_857_860(check):
    import random
    rng = random.Random(851)
    import itertools
    ext=[-2**31, -100, -1, 0, 1, 100, 2**31-1]
    check(854,itertools.product(ext,repeat=2),"maximum",max)
    def slots():
        points=sorted(rng.sample(range(25),rng.randrange(0,12,2)))
        intervals=list(zip(points[::2],points[1::2]))
        rng.shuffle(intervals)
        return intervals
    def meet(a,b,d):
        for i in range(25):
            if all(any(l<=i and i+d<=r for l,r in slots) for slots in (a,b)):return [i,i+d]
        return []
    check(857,((slots(),slots(),rng.randint(1,9)) for _ in range(100)),"minAvailableDuration",meet)
    def wash(a):
        if sum(a)%len(a):return -1
        start=tuple(a)
        q=[(start,0)]
        seen={start}
        for v,d in q:
            if len(set(v))==1:return d
            ops=[[j for j in range(len(a)) if abs(j-i)<=1 and (j==i or x)] for i,x in enumerate(v)]
            for steps in itertools.product(*ops):
                b=list(v)
                for i,j in enumerate(steps):
                    b[i]-=1;b[j]+=1
                t=tuple(b)
                if t not in seen:
                    seen.add(t)
                    q.append((t,d+1))
        return -1
    check(860,((list(a),) for n in range(1,5) for a in itertools.product(range(3),repeat=n)),"findMinMoves",wash)


def cases(check):
    ranks_851_853_858_859(check)
    ranks_852_855_856(check)
    ranks_854_857_860(check)
