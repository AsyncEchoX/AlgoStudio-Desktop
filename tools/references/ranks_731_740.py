"""Independent checks for CodeTop ranks 731–740."""


def ranks_731_735_739(check):
    import random
    rng = random.Random(731)
    def rectangles():
        for _ in range(96):
            a=[]
            for _ in range(rng.randint(1,8)):
                x,u=sorted(rng.sample(range(10),2))
                y,v=sorted(rng.sample(range(10),2))
                a.append([x,y,u,v])
            yield a,
    check(731, rectangles(), "rectangleArea", lambda a: len({(x,y) for i,j,r,c in a for x in range(i,r) for y in range(j,c)}))
    def enclaves(a):
        land={(r,c) for r,row in enumerate(a) for c,x in enumerate(row) if x}
        def enclosed(p):
            seen={p}
            for _ in range(len(land)):
                seen |= {q for q in land if any(abs(q[0]-u)+abs(q[1]-v)==1 for u,v in seen)}
            return all(0<u<len(a)-1 and 0<v<len(a[0])-1 for u,v in seen)
        return sum(enclosed(p) for p in land)
    check(735, (([[rng.randrange(2) for _ in range(5)] for _ in range(4)],) for _ in range(66)), "numEnclaves", enclaves)
    def tables():
        for _ in range(100):
            n=rng.randrange(21)
            yield [3,1,2], ["A","B","C"], rng.choices("abc", k=n), rng.choices(range(4),k=n), rng.choices([1,2,3],k=n)
    def employees(d,l,p,w,t):
        rows=[]
        for u in sorted(d):
            group=[i for i in range(len(p)) if t[i]==u]
            order=sorted(group,key=lambda i:-w[i])
            for i in order:
                if w[i]!=w[order[0]]:
                    break
                rows.append(f"{l[d.index(u)]} {p[i]} {w[i]}")
        return rows
    check(739,tables(),"departmentHighestSalary",employees)


def ranks_732_733_734_740(check):
    from .support import arrays, words, spans
    from functools import lru_cache


    @lru_cache(None)
    def partition(s,k):
        if k==0:
            return not s
        if k>len(s):
            return False
        for mask in range(1,1<<len(s),2):
            part = "".join(x for i,x in enumerate(s) if mask>>i&1)
            if sum(part.count(x)%2 for x in set(part))<2 and partition(
                    "".join(x for i,x in enumerate(s) if not mask>>i&1), k-1):
                return True
        return False

    check(732,((a,l,r) for a, in arrays((0,1,2),5,1) for l in range(3) for r in range(l,3)),
          "numSubarrayBoundedMax", lambda a,l,r:sum(l<=max(s)<=r for s in spans(a)))
    check(733,arrays((0,4,100),6,2),"smallerNumbersThanCurrent",lambda a:[sum(y<x for y in a) for x in a])
    check(734,((a,k) for a, in arrays((1,2,3),5,1) for k in range(1,len(a)+1)),
          "numberOfSubarrays",lambda a,k:sum(sum(x%2 for x in s)==k for s in spans(a)))
    check(740,((w,k) for w in words("abc",6,1) for k in range(1,len(w)+2)), "canConstruct",partition)


def ranks_736_737_738(check):
    from .support import arrays,trees,traverse
    from types import SimpleNamespace
    def spans(a):
        return [i-max([j for j in range(i) if a[j]>x],default=-1) for i,x in enumerate(a)]
    check(736,arrays((1,2,3),6,1),"spans",spans)
    def node(i,n,k):
        if i<n:
            return SimpleNamespace(val=i,children=[node(j,n,k) for j in range(i*k+1,min(i*k+k+1,n))])
    def expected(t):
        if t is None:
            return []
        todo=[t]
        out=[]
        while todo:
            x=todo.pop(0)
            out.append(x.val)
            todo[:0]=x.children
        return out
    check(737, ((node(0,n,k),) for n in range(22) for k in range(1,6)),"preorder",expected)
    def valid(t,lo,hi):
        return t is None or lo<t.val<hi and valid(t.left,lo,t.val) and valid(t.right,t.val,hi)
    def maximum(root):
        return max([0]+[sum(n.val for n in traverse(t)) for t in traverse(root) if valid(t,-40001,40001)])
    check(738, ((t,) for t in trees(4,alphabet=(-1,0,1,2))),"maxSumBST",maximum)


def cases(check):
    ranks_731_735_739(check)
    ranks_732_733_734_740(check)
    ranks_736_737_738(check)
