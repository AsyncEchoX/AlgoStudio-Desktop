"""Independent checks for CodeTop ranks 821–830."""


def ranks_821_826_830(check):
    from .support import arrays,trees,search_trees,traverse
    from itertools import chain
    check(821,((n,) for n in range(1,101)), "sumNums", lambda n:sum(range(1,n+1)))
    def largest(t):
        def fits(node,lower,upper):
            return node is None or (lower<node.val<upper and fits(node.left,lower,node.val) and fits(node.right,node.val,upper))
        return max((len(list(traverse(node))) for node in traverse(t) if fits(node,float("-inf"),float("inf"))),default=0)
    check(826,((t,) for t in chain(trees(4,alphabet=(-1,0,1)),search_trees(5))), "largestBSTSubtree",largest)
    def fix(a):
        return any(b==sorted(b) for i in range(len(a)) for x in set(a) for b in [a[:i]+[x]+a[i+1:]])
    check(830,arrays((-1,0,1),6,1),"checkPossibility",fix)


def ranks_822_825_828_829(check):
    from .support import matrices,subsets
    from itertools import product
    from collections import Counter
    import ast
    def boundary(g):
        m,n=len(g),len(g[0])
        return max((k*k for i in range(m) for j in range(n) for k in range(1,min(m-i,n-j)+1)
                    if all(g[x][y]==1 for x in range(i,i+k) for y in range(j,j+k)
                           if x in (i,i+k-1) or y in (j,j+k-1))),default=0)
    check(822,matrices(((1,1),(1,4),(3,2),(3,3)),(0,1)),"largest1BorderedSquare",boundary)
    def algebra(expression,names,vals):
        assigned=dict(zip(names,vals))
        def parse(node):
            if isinstance(node,ast.Name):
                return Counter({():assigned[node.id]}) if node.id in assigned else Counter({(node.id,):1})
            if isinstance(node,ast.Constant):
                return Counter({():node.value})
            a,b=parse(node.left),parse(node.right)
            if isinstance(node.op,ast.Add):
                a.update(b)
                return a
            if isinstance(node.op,ast.Sub):
                a.subtract(b)
                return a
            assert isinstance(node.op,ast.Mult)
            out=Counter()
            for left in a:
                for right in b:
                    out[tuple(sorted(left+right))]+=a[left]*b[right]
            return out
        poly=parse(ast.parse(expression.strip(),mode="eval").body)
        return ["*".join((str(poly[p]),*p)) for p in sorted(poly,key=lambda x:(-len(x),x)) if poly[p]]
    def expressions():
        for a,b,c in product(("a","aa","xy","3"),repeat=3):
            for op1,op2 in product("+-*",repeat=2):
                yield f"{a} {op1} {b} {op2} {c}",[],[]
                yield f"{a}{op1}({b}{op2}{c})",["a","foo"],[-2,0]
                yield f"({a} {op1} {b}) * ({c} {op2} xy)",["aa"],[3]
        yield "(a+b)*(a-b)*(a+b)*(a-b)*(a+b)*(a-b)*(a+b)*(a-b)",[],[]
        yield "999999999 * 999999999",[],[]
    check(825,expressions(),"basicCalculatorIV",algebra)
    def plans(n,p,g,v):
        if len(g)==32:
            return pow(2,32,1000000007)
        return sum(sum(g[i] for i in s)<=n and sum(v[i] for i in s)>=p for s in subsets(range(len(g))))
    def tasks():
        for items in product(((1,0),(2,1),(1,2)),repeat=4):
            g,v=map(list,zip(*items))
            for n in (1,2,4,6):
                for p in range(5):
                    yield n,p,g,v
        yield 32,0,[1]*32,[0]*32
    check(828,tasks(),"profitableSchemes",plans)
    def falling(g):
        n=len(g)
        return min(sum(g[i][j] for i,j in enumerate(cols)) for cols in product(range(n),repeat=n)
                   if all(abs(x-y)<=1 for x,y in zip(cols,cols[1:])))
    check(829,matrices(((1,1),(2,2),(3,3)),(-2,1)),"minFallingPathSum",falling)


def ranks_823_824_827(check):
    import random
    rng = random.Random(821)
    from itertools import product
    def diff(a,b):
        return sum(x!=y for x,y in zip(a,b))==1
    def reachable(a,b,w):
        pool={a}
        for _ in w:
            pool|={x for x in w if any(diff(x,y) for y in pool)}
        return a,b,w,b in pool
    def path(ref,p):
        a,b,w,ok=ref
        if not ok:return p==[]
        return bool(p) and p[0]==a and p[-1]==b and all(y in w and diff(x,y) for x,y in zip(p,p[1:]))
    words=["".join(t) for t in product("ab",repeat=3)]
    check(823,((rng.choice(words),rng.choice(words),rng.choices(words,k=rng.randrange(13))) for _ in range(135)),
          "findLadders",reachable,equivalent=path)
    def reveal(g,pos):
        a=[r[:] for r in g]
        def expand(i,j):
            if a[i][j]=="M":
                a[i][j]="X"
                return
            if a[i][j]!="E":return
            around=[(u,v) for u in range(len(a)) for v in range(len(a[0])) if max(abs(i-u),abs(j-v))==1]
            t=sum(a[u][v]=="M" for u,v in around)
            a[i][j]=str(t) if t else "B"
            if t==0:
                for u,v in around:expand(u,v)
        expand(*pos)
        return a
    check(824,(([rng.choices("MEEEE",k=n) for _ in range(m)],[rng.randrange(m),rng.randrange(n)]) for m in range(1,7) for n in range(1,7) for _ in range(4)),
          "updateBoard",reveal)
    constraints=[x+op+y for x,y,op in product("abcd","abcd",["==","!="])]
    def assign(e):
        for t in product(range(4),repeat=4):
            d=dict(zip("abcd",t))
            if all((d[r[0]]==d[r[3]])==(r[1]=="=") for r in e):return True
        return False
    check(827,((rng.choices(constraints,k=rng.randint(1,10)),) for _ in range(118)),"equationsPossible",assign)


def cases(check):
    ranks_821_826_830(check)
    ranks_822_825_828_829(check)
    ranks_823_824_827(check)
