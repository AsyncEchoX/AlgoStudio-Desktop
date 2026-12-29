"""Independent checks for CodeTop ranks 801–810."""


def ranks_801_804_806_809_810(check):
    import itertools as it
    from .support import trees,search_trees,paths,traverse
    from .ranks_251_300 import common
    from .ranks_051_100 import balanced
    check(801, ((t,x,y) for t in search_trees(5,2) for x,y in it.permutations(paths(t).values(),2)), "lowestCommonAncestor",common)
    def values(t):
        p=paths(t)
        return [p[x] for x in sorted(p,key=lambda x:(len(x),x))]
    check(804, ((t,) for t in trees(6)), "levelOrder",values)
    check(806, ((t,) for t in trees(7)), "isBalanced",balanced)
    def samples():
        for t in search_trees(5):
            for node in traverse(t):
                node.val+=2
            for lo,hi in it.combinations_with_replacement(range(6),2):
                yield t,lo,hi
    def trim(t,lo,hi):
        m=paths(t)
        return [v for k,v in sorted(m.items()) if lo<=v<=hi]
    def checktrim(name,fn,args):
        t,lo,hi=args
        original=[x for x in traverse(t,"LNR") if lo<=x.val<=hi]
        out=fn(*args)
        assert list(traverse(out,"LNR"))==original
        return [x.val for x in traverse(out)]
    check(809,samples(),"trimBST",trim,invoke=checktrim)
    def pairs():
        for t in search_trees(5,1):
            t.parent=None
            for v in traverse(t):
                for x in (v.left,v.right):
                    if x:
                        x.parent=v
            order=list(traverse(t,"LNR"))
            yield from zip(order,order[1:]+[None])
    def verify(name,fn,args):
        x,y=args
        return fn(x) is y
    check(810,pairs(),"inorderSuccessor",lambda x,y:True,invoke=verify)


def ranks_802_803_805(check):
    import random
    rng = random.Random(801)
    from collections import Counter
    def word():
        return "".join(rng.choices("abc",k=rng.randint(1,16)))
    check(802,((word(),word()) for _ in range(130)),"canConstruct",lambda a,b:not (Counter(a)-Counter(b)))
    def balanced(a):
        options=(a[i:j] for i in range(len(a)) for j in range(i+1,len(a)+1) if sum(s.isdigit() for s in a[i:j])*2==j-i)
        return max(options,key=len,default=[])
    check(803,((rng.choices(["a","BC","z","14","00","1"],k=rng.randrange(15)),) for _ in range(100)),"findLongestSubarray",balanced)
    def leads(n,e,s,d):
        def visit(u,seen):
            if u in seen:return False
            adj={v for a,v in e if a==u}
            return all(visit(v,seen|{u}) for v in adj) if adj else u==d
        return visit(s,set())
    check(805,((n,[rng.choices(range(n),k=2) for i in range(rng.randrange(11))],rng.randrange(n),rng.randrange(n)) for n in range(1,8) for _ in range(30)),"leadsToDestination",leads)


def ranks_807_808(check):
    from .support import arrays
    def pyramid(p,r,c):
        cells=[p]
        for i in range(r):
            overflow=[0]+[max(0,x-2**i) for x in cells]+[0]
            cells=[x+y for x,y in zip(overflow,overflow[1:])]
        return min(cells[c]/2**r,1.0)
    check(807,((p,r,c) for p in range(41) for r in range(9) for c in range(r+1)),"champagneTower",pyramid)
    def shortest(a):
        for k in range(len(a)):
            for j in range(len(a)-k+1):
                b=a[:j]+a[j+k:]
                if b==sorted(b):
                    return k
    check(808,arrays((0,1,2),7,1),"findLengthOfShortestSubarray",shortest)


def cases(check):
    ranks_801_804_806_809_810(check)
    ranks_802_803_805(check)
    ranks_807_808(check)
