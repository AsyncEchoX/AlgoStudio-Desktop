"""Independent checks for CodeTop ranks 971–980."""


def ranks_971_974_978(check):
    from types import SimpleNamespace
    import random,itertools as it
    rng=random.Random(971)
    def reorder(logs):
        a,b=[],[]
        for x in logs:
            k,*parts=x.split()
            if parts[0].isdigit():
                b.append(x)
            else:
                a.append((parts,k,x))
        return [x for _,__,x in sorted(a)]+b
    def inputs():
        for _ in range(230):
            yield ([str(i)+" "+rng.choice(["12 8","a","a b","ab a","c","aaa","0"]) for i in range(rng.randint(1,15))],)
    check(971,inputs(),"reorderLogFiles",reorder)
    def missing(a,l,h):
        out=[]
        for i in range(l,h+1):
            if i not in a:
                if not out or out[-1][1]!=i-1:
                    out.append([i,i])
                else:
                    out[-1][1]=i
        return out
    check(974,((list(a),-4,4) for n in range(10) for a in it.combinations(range(-4,5),n)),"findMissingRanges",missing)
    def nodes():
        yield (None,)
        for size in range(1,23):
            for _ in range(6):
                a=[SimpleNamespace(val=rng.randint(-10,10),children=[]) for i in range(size)]
                for i in range(1,size):
                    a[rng.randrange(i)].children.append(a[i])
                yield (a[0],)
    def expected(t):
        stack=[(t,False)] if t else []
        out=[]
        while stack:
            node,ready=stack.pop()
            if ready:
                out.append(node.val)
            else:
                stack.append((node,True))
                stack.extend((x,False) for x in reversed(node.children))
        return out
    check(978,nodes(),"postorder",expected)


def ranks_972_975_979_980(check):
    import random
    rng = random.Random(971)
    import itertools
    def last(ids,names,weight,turn):
        people=sorted(zip(turn,names,weight))
        return [p for (r,p,w),total in zip(people,itertools.accumulate(v for t,n,v in people)) if total<=1000][-1]
    check(972,((list(range(n)),[chr(65+i) for i in range(n)],rng.choices(range(1,850),k=n),rng.sample(range(1,n+1),n)) for n in range(1,22) for _ in range(4)),"lastPassenger",last)
    def staff(ids,w,boss,target):
        return w[ids.index(target)]+sum(staff(ids,w,boss,u) for u,p in zip(ids,boss) if p==target)
    def teams():
        for n in range(1,21):
            for _ in range(4):
                ids=rng.sample(range(1,2001),n)
                yield ids,rng.choices(range(-100,101),k=n),[rng.choice([0]+ids[:i]) for i in range(n)],rng.choice(ids)
    check(975,teams(),"getImportance",staff)
    def rebuild(a,seq):
        if set(a)!=set(itertools.chain.from_iterable(seq)):return False
        def subseq(p,x):
            it=iter(p)
            return all(c in it for c in x)
        return [p for p in itertools.permutations(a) if all(subseq(p,x) for x in seq)]==[tuple(a)]
    check(979,((rng.sample(range(1,n+1),n),[rng.sample(range(1,n+1),rng.randint(1,n)) for _ in range(rng.randrange(8))]) for n in range(1,7) for _ in range(18)),"sequenceReconstruction",rebuild)
    def redundant(e):
        for i in reversed(range(len(e))):
            links=e[:i]+e[i+1:]
            seen={1}
            for _ in links:
                for a,b in links:
                    if a in seen or b in seen:seen.update([a,b])
            if len(seen)==len(e):return e[i]
    def graphs():
        for n in range(3,13):
            for _ in range(8):
                e=[[i,rng.randrange(1,i)] for i in range(2,n+1)]
                e.append(rng.choice([[i,j] for i in range(2,n+1) for j in range(1,i) if [i,j] not in e]))
                rng.shuffle(e)
                yield e,
    check(980,graphs(),"findRedundantConnection",redundant)


def ranks_973_976_977(check):
    from .support import matrices, subsets
    from itertools import combinations
    def square(a,t):
        m,n=len(a),len(a[0])
        return max((s for s in range(1,min(m,n)+1) for i in range(m-s+1) for j in range(n-s+1) if sum(sum(row[j:j+s]) for row in a[i:i+s])<=t),default=0)
    check(973,((a,t) for a, in matrices(((1,2),(2,3),(3,3)),(0,2)) for t in (0,2,6,10)), "maxSideLength",square)
    def city(a):
        return min(sum(row[int(i not in first)] for i,row in enumerate(a)) for first in combinations(range(len(a)),len(a)//2))
    check(976,matrices(((2,2),(4,2)),(1,7)),"twoCitySchedCost",city)
    def chain(a):
        return min((w for w in a if all(w[:i] in a for i in range(1,len(w)))),key=lambda s:(-len(s),s),default="")
    check(977,((list(words),) for words in subsets(["aba","baa","ab","aa","b","a","ba","bb"]) if words),"longestWord",chain)


def cases(check):
    ranks_971_974_978(check)
    ranks_972_975_979_980(check)
    ranks_973_976_977(check)
