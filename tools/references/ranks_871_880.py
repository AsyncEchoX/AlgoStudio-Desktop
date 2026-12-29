"""Independent checks for CodeTop ranks 871–880."""


def ranks_871_874_879(check):
    import random
    rng = random.Random(871)
    def candies(s,c,k,b,start):
        def search(opened):
            acquired=set(start)|{v for u,v in b if u in opened}
            unlocked={i for i,x in enumerate(s) if x}|{v for u,v in k if u in opened}
            return max((c[i]+search(opened|{i}) for i in (acquired&unlocked)-opened),default=0)
        return search(set())
    def boxes():
        for _ in range(84):
            n=rng.randint(2,6)
            yield (rng.choices([0,1],k=n),rng.choices(range(1,20),k=n),
                   [rng.sample(range(n),2) for i in range(5)],[[rng.randrange(i),i] for i in range(1,n) if rng.randrange(2)],
                   rng.sample(range(n),rng.randrange(n+1)))
    check(871,boxes(),"maxCandies",candies)
    def border(a,r,c,k):
        cells={(i,j) for i,row in enumerate(a) for j,x in enumerate(row) if x==a[r][c]}
        def around(i,j):
            return {(i-1,j),(i+1,j),(i,j-1),(i,j+1)}
        part={(r,c)}
        for _ in cells:
            part|=cells&set.union(*(around(*x) for x in part))
        return [[k if (i,j) in part and not around(i,j)<=part else x for j,x in enumerate(row)] for i,row in enumerate(a)]
    check(874,(([rng.choices([1,1,2],k=n) for _ in range(m)],rng.randrange(m),rng.randrange(n),rng.randint(1,4)) for m in range(1,7) for n in range(1,7) for _ in range(3)),"colorBorder",border)
    import statistics
    def sample(a):
        values=[x for x,n in a for i in range(n)]
        return [min(values),max(values),statistics.mean(values),statistics.median(values),statistics.mode(values)]
    check(879,((list(zip(rng.sample(range(256),n),rng.sample(range(1,41),n))),) for n in range(1,30) for _ in range(4)),
          "sampleStats",sample,equivalent=lambda x,y:len(y)==5 and all(abs(a-b)<=1e-6 for a,b in zip(x,y)))


def ranks_872_873_875(check):
    import itertools as it
    from functools import cache
    from .support import trees,search_trees,traverse
    from .ranks_051_100 import balanced
    @cache
    def game(a):
        if not a:
            return 0
        return max(sorted(a[i] for i in group)[1]+game(tuple(v for i,v in enumerate(a) if i not in group)) for group in it.combinations(range(len(a)),3) if 0 in group)
    check(872,((list(a),) for n in (3,6,9) for a in it.combinations_with_replacement((1,3,4,10),n)),"maxCoins",lambda a:game(tuple(a)))
    def audit(name,fn,args):
        t=args[0]
        original=set(traverse(t))
        out=fn(t)
        assert balanced(out)
        if "vine" in name:
            assert set(traverse(out))==original
        return [n.val for n in traverse(out,"LNR")]
    check(873,((t,) for t in search_trees(6)),"balanceBST",lambda t:sorted(n.val for n in traverse(t)),invoke=audit)
    def expr(t):
        if not t:
            return ""
        return f"{t.val}({expr(t.left)})({expr(t.right)})".removesuffix("()").removesuffix("()")
    check(875,((t,) for t in trees(5,alphabet=(-1,2))),"tree2str",expr)


def ranks_876_877_878_880(check):
    from .support import words,arrays
    from itertools import product,combinations
    from functools import lru_cache
    @lru_cache(None)
    def shortest(s):
        costs=[len(s)]
        for i in range(1,len(s)):
            costs.append(shortest(s[:i])+shortest(s[i:]))
            times=len(s)//i
            if times>1 and s[:i]*times==s:
                costs.append(len(str(times))+2+shortest(s[:i]))
        return min(costs)
    def valid(expected,out):
        s,size=expected
        if len(out)!=size or (size==len(s) and out!=s):
            return False
        stack=[]
        word=""
        i=0
        while i<len(out):
            if 'a'<=out[i]<='z':
                word+=out[i]
            elif out[i]==']':
                if not stack or not word:
                    return False
                before,k=stack.pop()
                word=before+word*k
            elif '1'<=out[i]<='9':
                start=i
                while i<len(out) and out[i].isdigit():
                    i+=1
                k=int(out[start:i])
                if i==len(out) or out[i]!='[' or not 2<=k<=len(s):
                    return False
                stack.append((word,k))
                word=""
            else:
                return False
            if len(word)>len(s):
                return False
            i+=1
        return not stack and word==s
    texts=list(words('ab',8,1))+['a'*i for i in range(9,33)]+[w*k for w in words('ab',4,1) for k in range(3,7)]
    texts+=['abbbabbbcabbbabbbc','ab'*5+'a'*10,'abaaaaa'*4,'aaabbbc'*4]
    check(876,((s,) for s in texts),"encode",lambda s:(s,shortest(s)),equivalent=valid)
    def playlists(n,g,k):
        return sum(len(set(p))==n and all(p[i] not in p[max(i-k,0):i] for i in range(g)) for p in product(range(n),repeat=g))
    check(877,((n,g,k) for n in range(1,5) for g in range(n,8) for k in range(n)),"numMusicPlaylists",playlists)
    def victory(n,target):
        @lru_cache(None)
        def win(left,need):
            return any(x>=need or not win(left[:j]+left[j+1:],need-x) for j,x in enumerate(left))
        return sum(range(1,n+1))>=target and win(tuple(range(1,n+1)),target)
    check(878,((n,t) for n in range(1,9) for t in range(40)),"canIWin",victory)
    def arrange(a,m):
        n=len(a)
        def score(cuts):
            blocks=[a[l:r] for l,r in zip((0,)+cuts,cuts+(n,))]
            return max(sum(block)-max(block) for block in blocks)
        return min(score(c) for k in range(min(n,m)) for c in combinations(range(1,n),k))
    check(880,((a,m) for a, in arrays((1,2,5),5,1) for m in range(1,6)),"minTime",arrange)


def cases(check):
    ranks_871_874_879(check)
    ranks_872_873_875(check)
    ranks_876_877_878_880(check)
