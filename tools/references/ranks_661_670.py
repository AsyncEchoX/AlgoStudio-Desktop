"""Independent checks for CodeTop ranks 661–670."""


def ranks_661_662_663(check):
    import random
    rng = random.Random(661)
    check(661, ((rng.choices(range(1,n+1),k=n),) for n in range(1,33) for _ in range(3)), "findDisappearedNumbers",
          lambda a: sorted(set(range(1,len(a)+1))-set(a)))
    texts = ["", "  ", " x  y ", "a%20 %", "课 件", "a😀  b"] + ["".join(rng.choices(" a%中 2", k=rng.randrange(65))) for _ in range(80)]
    check(662, ((s,) for s in texts), "replaceSpace", lambda s: s.replace(" ","%20"))
    integers = [0, 2**32-1] + [1<<i for i in range(32)] + [rng.getrandbits(32) for _ in range(200)]
    check(663, ((x,) for x in integers), "reverseBits", lambda x: int(format(x,"032b")[::-1],2))


def ranks_664_666_668_670(check):
    from .support import arrays, linked, nodes, trees, paths, traverse, search_trees
    def doubly(a):
        head=linked(a[0])
        prior=None
        for node in nodes(head):
            node.prev=prior
            prior=node
        return (head,)
    def undo(name,method,args):
        before=nodes(args[0])
        out=nodes(method(*args))
        assert out==before[::-1]
        assert all(n.prev is p for n,p in zip(out,[None]+out))
        return [n.val for n in out]
    check(664, arrays(stop=6), "reverseList", lambda a:a[::-1],arguments=doubly,invoke=undo)
    def sums(root):
        p=paths(root)
        return {k:sum(v for v in p.values() if v>=x) for k,x in p.items()}
    def change(name, method, data):
        old=list(traverse(data[0]))
        out=method(*data)
        assert out is data[0] and old==list(traverse(out))
        return paths(out)
    def inputs():
        for t in search_trees(6):
            for x in traverse(t):
                x.val+=2
            yield t,
    check(666, inputs(),"convertBST",sums,invoke=change)
    def unique(name,method,args):
        first={}
        for x in nodes(args[0]):
            first.setdefault(x.val,x)
        out=nodes(method(*args))
        assert out==list(first.values())
        return [n.val for n in out]
    check(668, arrays((0,1,2),6), "removeDuplicateNodes", lambda a:list(dict.fromkeys(a)),arguments=lambda a:(linked(a[0]),),invoke=unique)
    check(670, ((t,) for t in trees(6)), "maxDepth", lambda t:max(map(len,paths(t)),default=-1)+1)


def ranks_665_667_669(check):
    from itertools import product, combinations
    from .support import words


    def split(s):
        for size in range(2,len(s)):
            for cuts in combinations(range(1,len(s)),size):
                a = [int(s[i:j]) for i,j in zip((0,*cuts),(*cuts,len(s)))]
                if "".join(map(str,a))==s and all(x+y==z for x,y,z in zip(a,a[1:],a[2:])):
                    yield a

    check(665,((w,) for w in words("012",6,1)),"splitIntoFibonacci",
          lambda s:min(split(s),key=lambda v:(len(str(v[0])),len(str(v[1]))),default=[]))
    check(667,((w,c) for w in words("abc",6,1) for c in sorted(set(w))),"shortestToChar",
          lambda w,c:[min(abs(i-j) for j,x in enumerate(w) if x==c) for i in range(len(w))])
    check(669,((m,n,k) for m,n in product(range(1,9),repeat=2) for k in range(1,m*n+1)), "findKthNumber",
          lambda m,n,k:sorted(i*j for i in range(1,m+1) for j in range(1,n+1))[k-1])


def cases(check):
    ranks_661_662_663(check)
    ranks_664_666_668_670(check)
    ranks_665_667_669(check)
