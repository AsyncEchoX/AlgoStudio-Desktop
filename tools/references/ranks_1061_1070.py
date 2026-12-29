"""Independent checks for CodeTop ranks 1061–1070."""


def ranks_1061_1065_1066_1069(check):
    from .support import arrays, subsets, words
    from functools import lru_cache
    check(1061,arrays((-3,0,4),6,1),"runningSum",lambda a:[sum(a[:i+1]) for i in range(len(a))])
    def play(a):
        @lru_cache(None)
        def solve(l,r,alice):
            if l==r:return 0
            costs=[(sum(a[i:j]) if alice else -sum(a[i:j]))+solve(i,j,not alice) for i,j in ((l+1,r),(l,r-1))]
            return max(costs) if alice else min(costs)
        return solve(0,len(a),True)
    check(1065,arrays((1,3,7),6,2),"stoneGameVII",play)
    def join(a):
        def test(w):
            for mask in range(1,1<<(len(w)-1)):
                ends=[0]+[i for i in range(1,len(w)) if mask>>(i-1)&1]+[len(w)]
                if all(w[x:y] in a for x,y in zip(ends,ends[1:])):return True
            return False
        return sorted(w for w in a if test(w))
    check(1066,((list(a),) for a in subsets(["ba","aba","aa","a","b","ab","baa","ababa"]) if a),"findAllConcatenatedWordsInADict",join)
    def count(a,g):
        return sum(sum(a[i:j])==g for i in range(len(a)) for j in range(i+1,len(a)+1))
    check(1069,((a,g) for a, in arrays((0,1),8,1) for g in range(len(a)+1)),"numSubarraysWithSum",count)


def ranks_1062_1064_1070(check):
    from .support import traverse, search_trees, words
    import itertools
    def ranges():
        for t in search_trees(5):
            for node in traverse(t):
                node.val+=4
            for a,b in itertools.combinations_with_replacement(range(1,9),2):
                yield t,a,b
    check(1062,ranges(),"rangeSumBST",lambda t,a,b:sum(x.val for x in traverse(t) if a<=x.val<=b))
    def ordered(ops):
        a=[]
        out=[]
        for op in ops:
            if op=="pop":
                if a:
                    a.remove(min(a))
            elif op=="empty":
                out.append(int(not a))
            elif op=="peek":
                out.append(min(a,default=-1))
            else:
                a.append(int(op))
        return out
    check(1064,((list(seq),) for n in range(6) for seq in itertools.product(["-3","1","4","peek","pop","empty"],repeat=n)),"simulate",ordered)
    def cross(a,b,t):
        return any(u.val+v.val==t for u in traverse(a) for v in traverse(b))
    check(1070,itertools.product(search_trees(4),search_trees(4),range(-5,5)),"twoSumBSTs",cross)


def ranks_1063_1067_1068(check):
    import random
    rng = random.Random(1061)
    def regions(matrix,ops):
        data=[row[:] for row in matrix]
        out=[]
        for t,r,c,x,y in ops:
            if t==0:
                data[r][c]=x
            else:
                out.append(sum(sum(row[c:y+1]) for row in data[r:x+1]))
        return out
    runs=[]
    for m in range(1,7):
        for n in range(1,7):
            for _ in range(3):
                a=[[rng.randint(-1000000,1000000) for _ in range(n)] for _ in range(m)]
                ops=[]
                for _ in range(16):
                    r,x=sorted([rng.randrange(m),rng.randrange(m)])
                    c,y=sorted([rng.randrange(n),rng.randrange(n)])
                    ops.append([0,r,c,rng.randint(-1000000,1000000),0] if rng.randrange(2) else [1,r,c,x,y])
                runs.append((a,ops))
    check(1063,runs,"rangeSums",regions)
    pairs=[]
    for n in range(64):
        s="".join(rng.choices("abcd",k=n))
        t=list(s+rng.choice("abcdef"))
        rng.shuffle(t)
        pairs.append((s,"".join(t)))
    check(1067,pairs,"findTheDifference",lambda s,t:chr(sum(map(ord,t))-sum(map(ord,s))))
    import itertools
    def ranges(a):
        output=[]
        for k,g in itertools.groupby(enumerate(a),key=lambda p:p[1]-p[0]):
            block=[v for _,v in g]
            output.append(f"{block[0]}->{block[-1]}" if len(block)>1 else str(block[0]))
        return output
    check(1068,[([-2147483648,-2147483647,2147483647],)]+[(sorted(rng.sample(range(-35,40),rng.randint(0,48))),) for _ in range(120)],"summaryRanges",ranges)


def cases(check):
    ranks_1061_1065_1066_1069(check)
    ranks_1062_1064_1070(check)
    ranks_1063_1067_1068(check)
