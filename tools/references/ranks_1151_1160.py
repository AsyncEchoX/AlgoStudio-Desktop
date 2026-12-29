"""Independent checks for CodeTop ranks 1151–1160."""


def ranks_1151_1157_1159(check):
    import random
    rng = random.Random(1151)
    def apply(a,ops):
        values=list(a)
        ans=[]
        for op,x,y in ops:
            if op==0:
                ans.append(sum(values[x:y+1]))
            else:
                values[x]=y
        return ans
    queries=[([2147483647]*32,[[0,0,31],[1,0,-2147483648],[0,0,31]])]
    for n in range(1,33):
        for _ in range(3):
            a=[rng.randrange(-2**31,2**31) for _ in range(n)]
            ops=[]
            for _ in range(rng.randrange(31)):
                i,j=sorted([rng.randrange(n),rng.randrange(n)])
                ops.append([0,i,j] if rng.randrange(2) else [1,i,rng.randrange(-2**31,2**31)])
            queries.append((a,ops))
    check(1151,queries,"apply",apply)
    from collections import defaultdict
    import itertools
    def line(a):
        groups=defaultdict(list)
        for i,row in enumerate(a):
            for j,x in enumerate(row):
                for d,k in enumerate([i,j,i-j,i+j]):
                    groups[d,k].append(str(x))
        return max(len(block) for lane in groups.values() for block in "".join(lane).split("0"))
    boards=[([[rng.randrange(2) for _ in range(n)] for _ in range(m)],) for m in range(1,9) for n in range(1,9) for _ in range(2)]
    check(1157,boards,"longestLine",line)
    def exclusive(n,logs):
        active=[]
        events={}
        total=[0]*n
        for log in logs:
            i,op,t=log.split(":")
            events[int(t),op]=int(i)
        for t in range(max(k for k,op in events)+1):
            if (t,"start") in events:
                active.append(events[t,"start"])
            if active:
                total[active[-1]]+=1
            if (t,"end") in events:
                assert active.pop()==events[t,"end"]
        assert not active
        return total
    traces=[]
    for _ in range(90):
        n=rng.randint(1,12)
        events=[]
        active=[]
        t=0
        for i in range(rng.randint(1,20)):
            while active and rng.random()<0.48:
                events.append(f"{active.pop()}:end:{t}")
                t+=rng.randint(1,5)
            active.append(rng.randrange(n))
            events.append(f"{active[-1]}:start:{t}")
            t+=rng.randint(1,6)
        while active:
            events.append(f"{active.pop()}:end:{t}")
            t+=rng.randint(1,5)
        traces.append((n,events))
    traces.append((1,["0:start:0","0:end:0"]))
    check(1159,traces,"exclusiveTime",exclusive)


def ranks_1152_1154_1155_1160(check):
    import random,copy
    from .support import Node,trees,paths,traverse
    from types import SimpleNamespace
    rng=random.Random(1152)
    def emails():
        for _ in range(400):
            yield (["a"+"".join(rng.choices("b.+",k=rng.randrange(5)))+"@"+rng.choice(["a.com","ab.com","a.b.com"]) for _ in range(rng.randint(1,20))],)
    def address(items):
        pairs=set()
        for s in items:
            user,host=s.split("@")
            pairs.add(("".join(user.partition("+")[0].split(".")),host))
        return len(pairs)
    check(1152,emails(),"numUniqueEmails",address)
    def built(a):
        v=list(map(Node,a))
        for i in range(1,len(v)):
            setattr(v[(i-1)//2],"left" if i%2 else "right",v[i])
        return v[0]
    def newparents(a,more):
        seq=a+more
        return [[seq[(i-1)//2] for i in range(len(a),len(seq))],seq]
    def verify(name,solve,args):
        result=solve(*copy.deepcopy(args))
        root,more=args
        original=set(traverse(root))
        app=solve.__self__.CBTInserter(root)
        for x in more:
            app.insert(x)
            assert app.get_root() is root
        arr=[root]
        for node in arr:
            arr.extend(x for x in (node.left,node.right) if x)
        assert set(arr)>=original and len(arr)==len(original)+len(more)
        for i,node in enumerate(arr):
            for d,j in (("left",2*i+1),("right",2*i+2)):
                assert getattr(node,d) is (arr[j] if j<len(arr) else None)
        assert result[1]==[x.val for x in arr]
        return result
    check(1154,((rng.choices(range(1,6),k=n),rng.choices(range(1,9),k=k)) for n in range(1,32) for k in range(0,25,4)),"simulate",newparents,arguments=lambda t:(built(t[0]),t[1]),invoke=verify)
    def common(t):
        p=paths(t)
        if not p:
            return None
        bottom=max(map(len,p))
        candidates=[k for k in p if len(k)==bottom]
        while len(set(candidates))>1:
            candidates=[k[:-1] for k in candidates]
        return candidates[0]
    def identity(result,data):
        if data[0] is None:
            assert result is None
            return None
        def walk(t,key):
            if t:
                yield t,key
                yield from walk(t.left,key+"L")
                yield from walk(t.right,key+"R")
        return next(k for v,k in walk(data[0],"") if v is result)
    check(1155,((t,) for t in trees(5,alphabet=(1,2))),"subtreeWithAllDeepest",common,observe=identity)
    def nary():
        yield (None,)
        for n in range(1,23):
            for _ in range(10):
                nodes=[SimpleNamespace(val=rng.randrange(5),children=[]) for _ in range(n)]
                for i in range(1,n):
                    nodes[rng.randrange(i)].children.append(nodes[i])
                yield (nodes[0],)
    def expected(node):
        if node is None:
            return None
        return (node.val,tuple(map(expected,node.children)))
    def codec(name,solve,args):
        original=args[0]
        before=expected(original)
        def encoding(node,key=""):
            if node is None:
                return {}
            result={key:node.val}
            for i,child in enumerate(node.children):
                result.update(encoding(child,key+"L"+"R"*i))
            return result
        shape=encoding(original)
        source=solve.__self__
        binary=source.encode(original)
        assert paths(binary)==shape
        restored=source.decode(binary)
        assert expected(restored)==before and expected(original)==before
        result=solve(original)
        def ids(node):
            return set() if node is None else {id(node)}.union(*(ids(x) for x in node.children))
        assert ids(original).isdisjoint(ids(result))
        assert len(ids(result))==len(shape)
        return result
    check(1160,nary(),"roundTrip",expected,normalize=expected,invoke=codec)


def ranks_1153_1156_1158(check):
    from .support import matrices,words
    from itertools import product,combinations_with_replacement
    def block(a,k):
        m,n=len(a),len(a[0])
        return [[sum(a[x][y] for x in range(m) for y in range(n) if abs(i-x)<=k and abs(j-y)<=k) for j in range(n)] for i in range(m)]
    check(1153,((a,k) for a, in matrices(((1,3),(2,3),(3,3)),(1,4)) for k in (1,2,3)),"matrixBlockSum",block)
    def bill(a):
        best=0
        for p in product(range(3),repeat=len(a)):
            l=sum(x for x,y in zip(a,p) if y==1)
            if l>best and l==sum(x for x,y in zip(a,p) if y==2):best=l
        return best
    check(1156,((list(a),) for n in range(1,7) for a in combinations_with_replacement(range(1,5),n)),"tallestBillboard",bill)
    def decompose(s):
        best=1
        for mask in range(1<<(len(s)-1)):
            cuts=[0]+[j for j in range(1,len(s)) if mask>>(j-1)&1]+[len(s)]
            parts=[s[i:j] for i,j in zip(cuts,cuts[1:])]
            if parts==parts[::-1]:best=max(best,len(parts))
        return best
    check(1158,((s,) for s in words("ab",8,1)),"longestDecomposition",decompose)


def cases(check):
    ranks_1151_1157_1159(check)
    ranks_1152_1154_1155_1160(check)
    ranks_1153_1156_1158(check)
