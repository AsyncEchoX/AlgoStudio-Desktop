"""Independent checks for CodeTop ranks 1091–1100."""


def ranks_1091_1093_1100(check):
    import random
    rng = random.Random(1091)
    def skyline(buildings):
        out=[]
        prev=0
        for x in range(max(e for s,e,h in buildings)+1):
            h=max((h for i,j,h in buildings if i<=x<j),default=0)
            if h!=prev:
                out.append([x,h])
                prev=h
        return out
    check(1091,[([[i,i+rng.randint(1,9),rng.randint(1,8)] for i in rng.choices(range(20),k=rng.randint(1,18))],) for _ in range(120)],"getSkyline",skyline)
    def reshape(a,r,c):
        if len(a)*len(a[0])!=r*c:return a
        seq=sum(a,[])
        return [seq[i:i+c] for i in range(0,len(seq),c)]
    check(1093,[([[rng.randint(-9,9) for _ in range(n)] for _ in range(m)],r,c) for m in range(1,9) for n in range(1,9) for r,c in [(n,m),(m,m),(1,n)]],"matrixReshape",reshape)
    def components(n,edges):
        linked=[1<<i for i in range(n)]
        for i,j in edges:
            linked[i]|=1<<j
            linked[j]|=1<<i
        for k in range(n):
            for i in range(n):
                if linked[i]>>k & 1:
                    linked[i]|=linked[k]
        return len(set(linked))
    check(1100,[(n,[[rng.randrange(n),rng.randrange(n)] for _ in range(rng.randrange(49))]) for n in range(1,17) for _ in range(8)],"countComponents",components)


def ranks_1092_1094_1097(check):
    from itertools import product, combinations, permutations
    from fractions import Fraction
    from .support import words
    def straight(a):
        if a[0][0]==a[1][0]:return len({x for x,y in a})==1
        k=Fraction(a[1][1]-a[0][1],a[1][0]-a[0][0])
        return len({y-k*x for x,y in a})==1
    check(1092,(([list(x) for x in a],) for n in range(2,6) for a in combinations(product(range(-1,2),repeat=2),n)),"checkStraightLine",straight)
    check(1094,((list(a),) for n in range(1,7) for a in permutations(range(1,n+1))),"sortNatural",sorted,in_place=True)
    valid={""}
    for _ in range(5):valid|={s[:i]+"abc"+s[i:] for s in valid for i in range(len(s)+1)}
    check(1097,((s,) for s in sorted(set(words("abc",6,1))|(valid-{""}))),"isValid",lambda s:s in valid)


def ranks_1095_1096_1098_1099(check):
    import itertools,random
    from .support import nodes,linked,search_trees,traverse,words
    def remove(name,solve,args):
        head,k=args
        before=nodes(head)
        solve(before[k])
        result=nodes(head)
        assert all(x in before for x in result)
        return [x.val for x in result]
    check(1095,((list(range(n)),k) for n in range(3,22) for k in range(1,n-1)),"deleteNode",lambda a,k:a[:k]+a[k+1:],arguments=lambda t:(linked(t[0]),t[1]),invoke=remove)
    def succ(name,solve,args):
        t,index=args
        a=list(traverse(t,"LNR"))
        got=solve(t,a[index])
        assert got is (a+[None])[index+1]
        return got.val if got else None
    check(1096,((t,i) for t in search_trees(6,1) for i,_ in enumerate(traverse(t))),"inorderSuccessor",lambda t,i:(sorted(x.val for x in traverse(t))+[None])[i+1],invoke=succ)
    def model(seq):
        tree={"":{}}
        out=[]
        for token in seq:
            path,eq,value=token.partition("=")
            node=tree
            parts=path.split("/")
            for k in parts[:-1]:
                node=node.get(k,{})
            key=parts[-1]
            if eq:
                ok=key not in node and (len(parts)==2 or "value!" in node)
                if ok:
                    node[key]={"value!":int(value)}
                out.append(int(ok))
            else:
                out.append(node.get(key,{}).get("value!",-1))
        return out
    check(1098,((list(seq),) for seq in itertools.product(["/a=2","/a/b=3","/a=1","/a/b","/a","/b=5"],repeat=4)),"simulate",model)
    pool=list(words("abc",3,1))
    rng=random.Random(1099)
    def replacements(keys,sentence):
        return " ".join(min([w]+[k for k in keys if w.startswith(k)],key=len) for w in sentence.split())
    check(1099,((rng.sample(pool,rng.randrange(12))," ".join(rng.choices(pool,k=5))) for _ in range(512)),"replaceWords",replacements)


def cases(check):
    ranks_1091_1093_1100(check)
    ranks_1092_1094_1097(check)
    ranks_1095_1096_1098_1099(check)
