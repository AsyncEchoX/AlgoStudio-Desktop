"""Independent checks for CodeTop ranks 951–960."""


def ranks_951_955_956(check):
    from .support import arrays
    from functools import reduce
    from operator import xor
    from fractions import Fraction
    import random,itertools as it
    def triples(a):
        return sum(reduce(xor,a[i:j])==reduce(xor,a[j:k+1]) for i in range(len(a)) for j in range(i+1,len(a)) for k in range(j,len(a)))
    check(951,arrays((1,2,3),6,1),"countTriplets",triples)
    rng=random.Random(955)
    def happy(a,b,k):
        return max(sum(c for i,c in enumerate(a) if not b[i] or p<=i<p+k) for p in range(len(a)-k+1))
    check(955,((rng.choices(range(1001),k=n),rng.choices((0,1),k=n),k) for n in range(1,21) for k in range(1,n+1) for _ in range(4)),"maxSatisfied",happy)
    def average(a,k):
        return float(max(Fraction(sum(a[i:j]),j-i) for i in range(len(a)) for j in range(i+k,len(a)+1)))
    small=((a,k) for a, in arrays((-2,0,1),5,1) for k in range(1,len(a)+1))
    large=(([rng.randint(-10000,10000) for _ in range(24)],rng.randint(1,24)) for _ in range(240))
    check(956,it.chain(small,large),"findMaxAverage",average)


def ranks_952_953_960(check):
    from .support import arrays
    from itertools import combinations,product
    from functools import lru_cache
    totals=[0]
    for x in range(1,100001):
        s=str(x)
        totals.append(totals[-1]+(len(set(s))<len(s)))
    check(952,((n,) for n in list(range(1,130))+[998,999,1000,1001,1010,1023,10354,54321,99999,100000]),"numDupDigitsAtMostN",lambda n:totals[n])
    def partition(a,k):
        @lru_cache(None)
        def visit(i):
            if i==len(a):
                return 0
            return max((j-i)*max(a[i:j])+visit(j) for j in range(i+1,min(i+k,len(a))+1))
        return visit(0)
    check(953,((a,k) for a, in arrays((0,3,5),5,1) for k in range(1,len(a)+1)),"maxSumAfterPartitioning",partition)
    def routes(cities,start,finish,fuel):
        @lru_cache(None)
        def visit(city,f):
            count=int(city==finish)
            for j,pos in enumerate(cities):
                distance=abs(cities[city]-pos)
                if 0<distance<=f:
                    count+=visit(j,f-distance)
            return count%1000000007
        return visit(start,fuel)
    def choices():
        for n in (2,3,4):
            for coords in combinations((1,2,3,5,8),n):
                for i,j,f in product(range(n),range(n),range(9)):
                    yield list(reversed(coords)),i,j,f
        yield [1,2,3,4,5],2,2,200
        yield [1000000000,999999999,1],0,1,101
    check(960,choices(),"countRoutes",routes)


def ranks_954_957_958_959(check):
    import random
    rng = random.Random(951)
    import math,itertools
    def sight(points,angle,pos):
        x,y=pos
        polar=[math.degrees(math.atan2(b-y,a-x)) for a,b in points if (a,b)!=(x,y)]
        best=0
        for end in polar:
            start=end-angle
            best=max(best,sum(any(start-1e-9<=p+360*k<=end+1e-9 for k in (-1,0,1)) for p in polar))
        return best+len(points)-len(polar)
    angles=([[[0,1],[1,0],[1,1],[0,0],[1,0]],degree,[1,1]] for degree in (0,45,89,90,135,180,359))
    check(954,itertools.chain(angles,(([rng.choices(range(8),k=2) for i in range(rng.randint(1,24))],rng.randrange(360),rng.choices(range(8),k=2)) for _ in range(160))),
          "visiblePoints",sight)
    def puzzles():
        for _ in range(76):
            words=["".join(rng.choices("abcdefghz",k=rng.randrange(4,13))) for i in range(16)]
            yield words,["".join(rng.sample("abcdefghz",7)) for _ in range(6)]
    check(957,puzzles(),"findNumOfValidWords",lambda w,p:[sum(q[0] in t and set(t)<=set(q) for t in w) for q in p])
    def matrix(a,k):
        costs=[]
        for i,j in itertools.combinations(range(len(a)+1),2):
            for l,r in itertools.combinations(range(len(a[0])+1),2):
                val=sum(sum(row[l:r]) for row in a[i:j])
                if val<=k:costs.append(val)
        return max(costs,default=None)
    check(958,(([rng.choices(range(-8,8),k=n) for _ in range(m)],rng.randint(-20,25)) for m in range(1,7) for n in range(1,7) for _ in range(4)),"maxSumSubmatrix",matrix)
    def smash(stones):
        a=sorted(stones)
        while len(a)>1:
            d=a.pop()-a.pop()
            if d:a.append(d)
            a.sort()
        return sum(a)
    check(959,((rng.choices(range(1,1001),k=rng.randint(1,30)),) for _ in range(123)),"lastStoneWeight",smash)


def cases(check):
    ranks_951_955_956(check)
    ranks_952_953_960(check)
    ranks_954_957_958_959(check)
