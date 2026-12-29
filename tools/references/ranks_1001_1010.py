"""Independent checks for CodeTop ranks 1001–1010."""


def ranks_1001_1006_1007(check):
    from .support import arrays, words
    from itertools import product
    def match(a,x,b,y):
        source=a*x
        def valid(k):
            stream=iter(source)
            return all(ch in stream for ch in b*(y*k))
        return max(k for k in range(len(source)//(y*len(b))+1) if valid(k))
    check(1001,product(words("ab",3,1),[1,2,7],words("ab",2,1),[1,3]),"getMaxRepetitions",match)
    def lemonade(a):
        def visit(i,wallet):
            if i==len(a):return True
            from itertools import combinations
            for k in range(4):
                for ids in combinations(range(len(wallet)),k):
                    if sum(wallet[j] for j in ids)==a[i]-5 and visit(i+1,[v for j,v in enumerate(wallet) if j not in ids]+[a[i]]):
                        return True
            return False
        return visit(0,[])
    check(1006,arrays((5,10,20),6,1),"lemonadeChange",lemonade)
    def ramp(a):
        return max((j-i for i,x in enumerate(a) for j,y in enumerate(a) if i<j and x<=y),default=0)
    check(1007,arrays((0,1,2),6,2),"maxWidthRamp",ramp)


def ranks_1002_1003_1004_1005(check):
    import random
    rng = random.Random(1001)
    def prerequisites(n,edges,queries):
        pairs = {tuple(p) for p in edges}
        one = pairs.copy()
        for _ in range(n - 1):
            pairs |= {(u,w) for u,v in pairs for x,w in one if v == x}
        return [(u,v) in pairs for u,v in queries]
    def edges(n,m):
        return [[rng.randrange(n),rng.randrange(n)] for _ in range(m)]
    check(1002, [(n,edges(n,rng.randrange(25)),edges(n,rng.randrange(13))) for n in range(2,11) for _ in range(14)], "checkIfPrerequisite", prerequisites)
    def message(n,relation,k):
        def walk(u,left):
            if not left:
                return int(u == n - 1)
            return sum(walk(b,left-1) for a,b in relation if a == u)
        return walk(0,k)
    check(1003, [(n,edges(n,rng.randrange(11)),rng.randint(1,5)) for n in range(2,11) for _ in range(12)], "numWays", message)
    def path(n,graph,start,target):
        # Enumerate simple paths including the zero-edge path.
        def visit(u,used):
            return u == target or any(visit(b,used | {b}) for a,b in graph if a == u and b not in used)
        return visit(start,{start})
    check(1004, [(n,edges(n,rng.randrange(15)),rng.randrange(n),rng.randrange(n)) for n in range(1,10) for _ in range(13)], "findWhetherExistsPath", path)
    def smallest(a,b,t):
        graph = {c:set() for c in set(a+b+t)}
        for u,v in zip(a,b):
            graph[u].add(v)
            graph[v].add(u)
        def component(c):
            found = {c}
            todo = [c]
            while todo:
                for v in graph[todo.pop()] - found:
                    found.add(v)
                    todo.append(v)
            return min(found)
        return "".join(map(component,t))
    def letters(n):
        return "".join(rng.choices("abcdefghijklmnopqrstuvwxyz",k=n))
    check(1005, [(letters(n),letters(n),letters(rng.randint(1,40))) for n in range(1,41) for _ in range(3)], "smallestEquivalentString", smallest)


def ranks_1008_1009_1010(check):
    import itertools as it
    from .support import trees, paths
    def leafstrings(t):
        p=paths(t)
        return [[p[k[:i]] for i in range(len(k)+1)] for k in p if k+"L" not in p and k+"R" not in p]
    check(1008,((t,) for t in trees(5,alphabet=(0,1))),"sumRootToLeaf",lambda t:sum(int("".join(map(str,v)),2) for v in leafstrings(t)))
    check(1009,((t,) for t in trees(4,alphabet=(0,1,25))),"smallestFromLeaf",lambda t:min(("".join(chr(97+v) for v in reversed(a)) for a in leafstrings(t)),default=""))
    check(1010,it.chain(it.combinations_with_replacement(range(40),2),it.combinations_with_replacement(range(999999990,1000000001),2)),"countOdds",lambda l,h: sum(x%2 for x in range(l,h+1)))


def cases(check):
    ranks_1001_1006_1007(check)
    ranks_1002_1003_1004_1005(check)
    ranks_1008_1009_1010(check)
