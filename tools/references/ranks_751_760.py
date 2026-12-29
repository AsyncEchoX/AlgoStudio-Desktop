"""Independent checks for CodeTop ranks 751–760."""


def ranks_751_754_757(check):
    from itertools import product, combinations
    from .support import arrays, words, subsets


    def increments(a):
        return min(sum(b)-sum(a) for b in combinations(range(max(a)+len(a)),len(a))
                   if all(x<=y for x,y in zip(sorted(a),b)))


    def cost(a,b):
        return sum(map(ord,a+b))-2*max(sum(map(ord,s)) for s in set(subsets(a)) & set(subsets(b)))


    def split(a,k):
        return max(min(sum(a[i:j]) for i,j in zip((0,*cuts),(*cuts,len(a))))
                   for cuts in combinations(range(1,len(a)),k))

    check(751,arrays((0,1,3),5,1),"minIncrementForUnique",increments)
    check(754,product(words("az",5,1),repeat=2),"minimumDeleteSum",cost)
    check(757,((a,k) for a, in arrays((1,3,5),5,1) for k in range(len(a))),"maximizeSweetness",split)


def ranks_752_753_756(check):
    import random
    rng = random.Random(751)
    import itertools
    check(752,((rng.choices(range(-2,3),k=rng.randrange(41)),) for _ in range(96)),"consecutiveNumbers",
          lambda a:sorted({x for x,g in itertools.groupby(a) if len(list(g))>=3}))
    def boards():
        for _ in range(80):
            a=[[0]*3 for i in range(3)]
            for z in rng.sample(range(9),rng.randrange(8)):
                a[z//3][z%3]=rng.randint(1,100)
            yield a,
    def score(a):
        gold={complex(i,j):x for i,row in enumerate(a) for j,x in enumerate(row) if x}
        def walk(pos,used):
            if pos in used or pos not in gold:
                return 0
            return gold[pos]+max(walk(pos+d,used|{pos}) for d in (1,-1,1j,-1j))
        return max((walk(p,set()) for p in gold),default=0)
    check(753,boards(),"getMaximumGold",score)
    def servers(a):
        ps={(i,j) for i,row in enumerate(a) for j,x in enumerate(row) if x}
        return sum(any((i==r) != (j==c) for i,j in ps) for r,c in ps)
    check(756,(([[rng.randrange(2) for _ in range(4)] for _ in range(5)],) for _ in range(65)),"countServers",servers)


def ranks_755_758_759_760(check):
    import random
    import itertools as it
    from .support import Node,nodes,words
    rng=random.Random(755)
    def build(args):
        a,=args
        items=[Node(i%3) for i in range(len(a))]
        last={}
        for node,p in zip(items,a):
            node.child=None
            node.prev=last.get(p)
            if node.prev:
                node.prev.next=node
            elif p>=0:
                items[p].child=node
            last[p]=node
        if items:
            items[0].originals=items
        return (items[0] if items else None,)
    def order(a,p=-1):
        return [v for i,x in enumerate(a) if x==p for v in [i,*order(a,i)]]
    def observe(out,args):
        old=args[0].originals if args[0] else []
        result=nodes(out)
        assert len(result)==len(old)
        assert all(n.child is None and n.prev is p for n,p in zip(result,[None]+result))
        return [old.index(n) for n in result]
    check(755, (([rng.randrange(-1,i) for i in range(n)],) for n in range(21) for _ in range(8)),"flatten",order,arguments=build,observe=observe)
    def say(n):
        s="1"
        for _ in range(n-1):
            s="".join(str(len(list(run)))+x for x,run in it.groupby(s))
        return s
    check(758, ((n,) for n in range(1,13)), "countAndSay",say)
    check(759, ((s,) for s in words("abc",6)), "isUnique",lambda s:len(set(s))==len(s))
    check(760, ((list(" ".join(t)),) for n in range(1,5) for t in it.product(["A","ab","c1d"],repeat=n)),
          "reverseWords",lambda a:list(" ".join(reversed("".join(a).split()))),in_place=True)


def cases(check):
    ranks_751_754_757(check)
    ranks_752_753_756(check)
    ranks_755_758_759_760(check)
