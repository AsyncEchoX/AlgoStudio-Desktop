"""Independent checks for CodeTop ranks 1111–1120."""


def ranks_1111_1113_1115_1117(check):
    from .support import words, matrices
    from itertools import product,combinations_with_replacement
    from string import ascii_lowercase
    def broken(s):
        return min((v for i in range(len(s)) for ch in ascii_lowercase if (v:=s[:i]+ch+s[i+1:])!=v[::-1]),default="")
    check(1111,((s+mid+s[::-1],) for s in words("abc",4,0) for mid in ("","a","c") if s or mid),"breakPalindrome",broken)
    def flip(a):
        m,n=len(a),len(a[0])
        return max(sum((a[i][j]^f[i]^f[j+m])<<(n-1-j) for i in range(m) for j in range(n)) for f in product((0,1),repeat=m+n))
    check(1113,matrices(((1,1),(2,3),(3,3)),(0,1)),"matrixScore",flip)
    def mountain(a):
        return any(all(x<y for x,y in zip(a[:i],a[1:i+1])) and all(x>y for x,y in zip(a[i:],a[i+1:])) for i in range(1,len(a)-1))
    check(1115,((list(a),) for n in range(1,7) for a in product(range(3),repeat=n)),"validMountainArray",mountain)
    def choices(x):
        seen=set()
        while x not in seen:
            seen.add(x)
            x=2*x if x%2 else x//2
        return seen
    def deviation(a):
        return min(max(p)-min(p) for p in product(*(choices(x) for x in a)))
    check(1117,((list(a),) for n in range(2,5) for a in combinations_with_replacement(range(1,10),n)),"minimumDeviation",deviation)


def ranks_1112_1114_1116_1119(check):
    import itertools,re
    from .support import search_trees,traverse,words
    def verify(name,solve,args):
        order=list(traverse(args[0],"LNR"))
        h=solve(*args)
        out=[]
        for x in order:
            assert x is h and h.left is None
            out.append(h.val)
            h=h.right
        assert h is None
        return out
    check(1112,((t,) for t in search_trees(6)),"increasingBST",lambda t:sorted(x.val for x in traverse(t)),invoke=verify)
    check(1114,((w,) for w in words("abc",7,1)),"maxPower",lambda w:max(len(list(g)) for _,g in itertools.groupby(w)))
    def erase(s):
        while "#" in s:
            i=s.index("#")
            s=s[:max(i-1,0)]+s[i+1:]
        return s
    check(1116,itertools.product(words("ab#",4,1),repeat=2),"backspaceCompare",lambda a,b:erase(a)==erase(b))
    def reveal(a):
        cards=list(a)
        out=[]
        while cards:
            out.append(cards.pop(0))
            if cards:
                cards.append(cards.pop(0))
        return out
    check(1119,((list(a),) for n in range(1,7) for a in itertools.permutations(range(1,n+1))),"deckRevealedIncreasing",sorted,normalize=reveal)


def ranks_1118_1120(check):
    import random
    rng = random.Random(1111)
    def rook(a):
        r,c=next((r,c) for r,row in enumerate(a) for c,x in enumerate(row) if x=="R")
        ans=0
        for i,row in enumerate(a):
            for j,x in enumerate(row):
                if x!="p":continue
                if i==r and all(row[t]=="." for t in range(min(c,j)+1,max(c,j))):ans+=1
                if j==c and all(a[t][j]=="." for t in range(min(i,r)+1,max(i,r))):ans+=1
        return ans
    boards=[]
    for _ in range(120):
        a=[rng.choices(".....pB",k=8) for _ in range(8)]
        a[rng.randrange(8)][rng.randrange(8)]="R"
        boards.append((a,))
    check(1118,boards,"numRookCaptures",rook)
    from collections import Counter
    def managers(ids,names,dept,boss):
        lookup=dict(zip(ids,names))
        return [lookup[x] for x,c in sorted(Counter(boss).items()) if x and c>=5]
    groups=[]
    for _ in range(100):
        n=rng.randrange(33)
        ids=rng.sample(range(1,120),n)
        groups.append((ids,rng.choices(["Ann","Ada","Ed"],k=n),rng.choices(["HR","RD"],k=n),[rng.choice([0]+ids[:min(i,3)]) for i in range(n)]))
    check(1120,groups,"managers",managers)


def cases(check):
    ranks_1111_1113_1115_1117(check)
    ranks_1112_1114_1116_1119(check)
    ranks_1118_1120(check)
