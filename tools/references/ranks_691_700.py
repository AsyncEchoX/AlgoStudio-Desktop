"""Independent checks for CodeTop ranks 691–700."""


def ranks_691_696_698(check):
    import itertools as it
    from .support import trees, paths, traverse, search_trees
    def prefix(t):
        m=paths(t)
        if not m:
            return None
        depth=max(map(len,m))
        deep=[p for p in m if len(p)==depth]
        import os.path
        return os.path.commonprefix(deep)
    def observe(t,args):
        if args[0] is None:
            assert t is None
            return None
        assert t is not None
        def locate(node,p):
            if not node or node is t:
                return p if t is node else None
            return locate(node.left,p+"L") or locate(node.right,p+"R")
        return locate(args[0],"")
    check(691, ((t,) for t in trees(6)), "lcaDeepestLeaves",prefix,observe=observe)
    def pre(t):
        return tuple(p.val+3 for p in traverse(t))
    choices={pre(t) for t in search_trees(7)}
    check(696, ((list(p),) for n in range(7) for p in it.permutations(range(1,n+1))),"verifyPreorder",lambda a:tuple(a) in choices)
    def normalize(roots):
        order=[]
        for t in roots:
            a=[p.val for p in traverse(t,"LNR")]
            assert a==list(range(1,len(a)+1))
            order.append(tuple(p.val for p in traverse(t)))
        return sorted(order)
    check(698, ((n,) for n in range(1,6)),"generateTrees",lambda n:sorted(p for p in choices if len(p)==n),normalize=normalize)


def ranks_692_693_694(check):
    import random
    rng = random.Random(691)
    import itertools
    def bouquets(a,m,k):
        if m*k > len(a):
            return -1
        return min(max(max(a[j:j+k]) for j in starts)
                   for starts in itertools.combinations(range(len(a)-k+1),m)
                   if all(y-x>=k for x,y in zip(starts,starts[1:])))
    check(692, ((rng.choices(range(1,26),k=rng.randint(1,11)),rng.randint(1,5),rng.randint(1,4)) for _ in range(140)),
          "minDays", bouquets)
    def valid(params,p):
        n,k = params
        return sorted(p)==list(range(1,n+1)) and len({abs(x-y) for x,y in zip(p,p[1:])})==k
    check(693, ((n,k) for n in range(2,31) for k in range(1,n)), "constructArray", lambda n,k:(n,k), equivalent=valid)
    def walk(commands, obstacles):
        blocked = {complex(x,y) for x,y in obstacles}
        pos,direction = 0j,1j
        best = 0
        for c in commands:
            if c<0:
                direction *= 1j if c==-2 else -1j
            else:
                for _ in range(c):
                    if pos+direction in blocked:
                        break
                    pos += direction
                    best = max(best,round(abs(pos)**2))
        return best
    check(694, ((rng.choices([-2,-1,1,2,3,6,9],k=14),[[rng.randint(-4,4),rng.randint(-4,4)] for _ in range(10)])
                for _ in range(120)), "robotSim", walk)


def ranks_695_697_699_700(check):
    from itertools import product
    from math import prod
    from .support import arrays, spans


    def value(bits):
        return sum(x*(-2)**i for i,x in enumerate(bits[::-1]))


    def addition(a,b):
        v = value(a)+value(b)
        bits = []
        while v:
            digit = v%2
            bits.append(digit)
            v = (v-digit)//-2
        return bits[::-1] or [0]

    check(695,arrays(stop=7,start=1),"getMaxLen",
          lambda a:max((len(s) for s in spans(a) if prod(s)>0),default=0))
    check(697,((a,k,x) for a, in arrays((1,3,6),5,1) for k in range(1,len(a)+1) for x in (2,3,4)),
          "numOfSubarrays",lambda a,k,x:sum(sum(s)/k>=x for s in spans(a) if len(s)==k))
    valid = [a for a, in arrays((0,1),6,1) if len(a)==1 or a[0]]
    check(699,product(valid,repeat=2),"addNegabinary",addition)
    check(700,((a,x,y) for a, in arrays(stop=5,start=1) for x in range(-2,3) for y in range(x,3)),
          "countRangeSum",lambda a,x,y:sum(x<=sum(s)<=y for s in spans(a)))


def cases(check):
    ranks_691_696_698(check)
    ranks_692_693_694(check)
    ranks_695_697_699_700(check)
