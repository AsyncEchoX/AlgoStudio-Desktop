"""Independent checks for CodeTop ranks 881–890."""


def ranks_881_882_885_890(check):
    import random
    rng = random.Random(881)
    import itertools,string
    ext=[-2147483648,-2147483647,-1,0,1,2147483646,2147483647]
    pairs=list(itertools.product(ext,repeat=2))+[(rng.randint(-2**31,2**31-1),rng.randint(-2**31,2**31-1)) for _ in range(119)]
    check(881,pairs,"getSum",lambda a,b:(a+b+2**31)%2**32-2**31)
    def alien(words,order):
        for a,b in itertools.combinations(words,2):
            for u,v in itertools.zip_longest(a,b,fillvalue="/"):
                if u!=v:
                    if ("/"+order).index(u)>("/"+order).index(v):return False
                    break
        return True
    check(882,((["".join(rng.choices("abcd",k=rng.randint(1,6))) for i in range(rng.randint(1,6))],"".join(rng.sample(string.ascii_lowercase,26))) for _ in range(115)),"isAlienSorted",alien)
    def salaries(ids,names,people,pay,team):
        result=[]
        for d,label in sorted(zip(ids,names)):
            top=sorted({x for x,u in zip(pay,team) if u==d},reverse=True)[:3]
            result.extend(f"{label} {p} {q}" for p,q,u in zip(people,pay,team) if d==u and q in top)
        return result
    check(885,(([3,2,5],list("ABC"),rng.choices("ABC",k=n),rng.choices(range(6),k=n),rng.choices([3,2,5],k=n)) for n in range(21) for _ in range(4)),"topThreeSalaries",salaries)
    def crawl(w,e,s):
        def visit(u):
            if u in seen:return
            seen.add(u)
            for x,y in e:
                if x==u and w[s].split("/")[2]==w[y].split("/")[2]:visit(y)
        seen=set()
        visit(s)
        return [w[i] for i in sorted(seen)]
    urls=["http://ex.org","http://ex.org/a","http://ex.org/a/b","http://ex.org.more","http://ex.org/blog","http://ex.org.more/p"]
    check(890,((urls,[rng.choices(range(6),k=2) for i in range(rng.randrange(21))],rng.randrange(6)) for _ in range(120)),"crawl",crawl)


def ranks_883_886_887_888_889(check):
    from .support import trees,traverse,Node,paths
    import itertools as it
    from collections import Counter
    from os.path import commonprefix
    def lists():
        for n in range(6):
            for a in it.product(["a","ab","abc"],repeat=n):
                yield list(a),["b","a","ab","c","abc","ab"]
    check(883,lists(),"queries",lambda a,q:[Counter(a)[x] for x in q])
    def examples(rank):
        for t in trees(5):
            labels=paths(t)
            nodes={x.val:x for x in traverse(t)}
            for x in nodes.values():
                x.parent=None
            for x in nodes.values():
                for child in (x.left,x.right):
                    if child:
                        child.parent=x
            ids=list(nodes)
            if rank==886:
                nodes[-1],nodes[-2]=Node(-1),Node(-2)
                ids+= [-1,-2]
            sets=it.combinations(ids,2) if rank!=888 else it.chain.from_iterable(it.combinations(ids,k) for k in range(1,len(ids)+1))
            for keys in sets:
                addr={v:k for k,v in labels.items()}
                selected=[nodes[k] for k in keys]
                expected=None if any(k not in addr for k in keys) else nodes[labels[commonprefix([addr[k] for k in keys])]]
                args=(t,*selected) if rank==886 else tuple(selected) if rank==887 else (t,selected)
                yield args,expected
    def verify(name,fn,args):
        arguments,expected=args
        return fn(*arguments) is expected
    for rank in (886,887,888):
        check(rank,examples(rank),"lowestCommonAncestor",lambda a,x:True,invoke=verify)
    def longest(t):
        return max((len(path)-i for path in paths(t) for i in range(len(path)) if "LL" not in path[i:] and "RR" not in path[i:]),default=0)
    def inputs():
        for t in trees(7):
            for x in traverse(t):
                x.val+=1
            yield t,
    check(889,inputs(),"longestZigZag",longest)


def ranks_884(check):
    from .support import arrays,spans
    def brute(a,k):
        if k==100000:
            return max(0,sum(a)*k)%1000000007
        return max([0]+[sum(part) for part in spans(a*k)])%1000000007
    check(884,[(a,k) for a, in arrays((-3,0,2),5,1) for k in range(1,6)]+[([10000]*64,100000),([-10000]*64,100000)],"kConcatenationMaxSum",brute)


def cases(check):
    ranks_881_882_885_890(check)
    ranks_883_886_887_888_889(check)
    ranks_884(check)
