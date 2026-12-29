"""Independent checks for CodeTop ranks 811–820."""


def ranks_811_815_818(check):
    from .support import arrays,linked,nodes
    from itertools import combinations,combinations_with_replacement
    def reverse(name,fn,args):
        head,=args
        before=nodes(head)
        vals=[n.val for n in before]
        result=fn(head)
        assert nodes(head)==before and vals==[n.val for n in before]
        return result
    check(811, ((linked(a),) for a, in arrays((-1,0,1),6)), "reversePrint",lambda head:[n.val for n in reversed(nodes(head))],invoke=reverse)
    digits=lambda n:list(map(int,str(n)))
    check(815, ((digits(x),k) for x in [*range(101),999,9999,10**39,10**40-1] for k in (0,1,9,13,98,9999,10000)), "addToArrayForm",lambda num,k:digits(int(''.join(map(str,num)))+k))
    def inputs():
        for n in range(2,6):
            for a in combinations_with_replacement(range(-2,3),n):
                for target in sorted({x+y for x,y in combinations(a,2)}):
                    yield list(a),target
    check(818,inputs(),"twoSum",lambda a,t:list(min((x,y) for x,y in combinations(a,2) if x+y==t)))


def ranks_812_813_816(check):
    from .support import words,spans
    from functools import reduce
    from operator import and_
    def decode(s,k):
        out=""
        for x in s:
            out=out*int(x) if x.isdigit() else out+x
        return out[k-1]
    check(812,(("a"+s,k) for s in words("ab23",5,1) for k in [1,2]),"decodeAtIndex",decode)
    def window(s,t):
        def match(part):
            it=iter(part)
            return all(ch in it for ch in t)
        return min((p for p in spans(s) if match(p)),key=len,default="")
    check(813,((s,t) for s in words("ab",7,1) for t in words("ab",4,1)),"minWindow",window)
    check(816,((a,b) for a in range(101) for b in range(a,101)),"rangeBitwiseAnd",lambda a,b:reduce(and_,range(a,b+1)))


def ranks_814_817_819_820(check):
    import random
    rng = random.Random(811)
    powers={4**i for i in range(16)}
    check(814,((x,) for x in sorted({-(2**31),-1,0,2**31-1}|{4**i+d for i in range(16) for d in (-1,0,1)}|{2**j for j in range(31)})),
          "isPowerOfFour",lambda n:n in powers)
    check(817,(("".join(rng.choices("abcd",k=rng.randint(1,40))),rng.randint(1,8)) for _ in range(125)),
          "numKLenSubstrNoRepeats",lambda s,k:sum(len(set(s[i:i+k]))==k for i in range(len(s)-k+1)))
    def tour(n,e):
        adj=[set() for _ in range(n)]
        for u,v in e:
            if u!=v:adj[u].add(v);adj[v].add(u)
        def feasible(route,budget):
            if len(set(route))==n:return True
            if budget==0:return False
            return any(feasible(route+[x],budget-1) for x in adj[route[-1]])
        for length in range(n-1,2*n-1):
            if any(feasible([i],length) for i in range(n)):return length
        return -1
    check(819,((n,[rng.choices(range(n),k=2) for _ in range(rng.randrange(10))]) for n in range(1,6) for _ in range(18)),"shortestPathLength",tour)
    def sums(n,e):
        d=[[0 if i==j else 1000 for j in range(n)] for i in range(n)]
        for u,v in e:d[u][v]=d[v][u]=1
        for k in range(n):
            d=[[min(d[i][j],d[i][k]+d[k][j]) for j in range(n)] for i in range(n)]
        return list(map(sum,d))
    def trees():
        for n in range(1,13):
            for _ in range(7):
                p=rng.sample(range(n),n)
                e=[[p[i],p[rng.randrange(i)]] for i in range(1,n)]
                rng.shuffle(e)
                yield n,e
    check(820,trees(),"sumOfDistancesInTree",sums)


def cases(check):
    ranks_811_815_818(check)
    ranks_812_813_816(check)
    ranks_814_817_819_820(check)
