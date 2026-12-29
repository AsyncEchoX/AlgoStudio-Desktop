"""Independent checks for CodeTop ranks 891–900."""


def ranks_891_900(check):
    from .support import words
    from collections import Counter
    import itertools as it
    def feasible(s):
        return next((''.join(p) for p in it.permutations(s) if all(a.isdigit()!=b.isdigit() for a,b in zip(p,p[1:]))),"")
    def verify(name,fn,args):
        s,=args
        out=fn(s)
        if out:
            assert Counter(out)==Counter(s) and all(a.isdigit()!=b.isdigit() for a,b in zip(out,out[1:]))
        return bool(out)
    check(891,((s,) for s in words("a1b2",5,1)),"reformat",lambda s:bool(feasible(s)),invoke=verify)
    def read(name,fn,args):
        source,n=args
        pos=0
        def read4(tmp):
            nonlocal pos
            assert len(tmp)==4 and pos<n
            part=source[pos:pos+4]
            tmp[:len(part)]=part
            pos+=len(part)
            for i in range(len(part),4):
                tmp[i]="!"
            return len(part)
        fn.__self__.read4=read4
        buf=["?"]*(n+1)
        count=fn(buf,n)
        assert 0<=count<=n and len(buf)==n+1 and all(c=="?" for c in buf[count:])
        return count,"".join(buf[:count])
    check(900,((s,n) for s in ["",*words("Az",6,1),"abcdefg12","5"*60] for n in [*range(11),59,60,64]),"read",lambda s,n:(min(n,len(s)),s[:n]),invoke=read)


def ranks_892_893_894_896(check):
    import random
    rng = random.Random(891)
    import itertools,calendar
    def seat(n,a):
        total=0
        for r in range(1,n+1):
            free=set(range(1,11))-{s for row,s in a if row==r}
            choices=[set(range(i,i+4)) for i in (2,4,6)]
            total+=max(len(t) for k in range(4) for t in itertools.combinations(choices,k)
                       if set().union(*t)<=free and len(set().union(*t))==4*k)
        return total
    check(892,((n,rng.sample(list(itertools.product(range(1,n+1),range(1,11))),rng.randint(0,min(32,n*10)))) for n in range(1,10) for _ in range(15)),"maxNumberOfFamilies",seat)
    def crosses(a):
        z=0
        seen={0}
        for i,v in enumerate(a):
            for _ in range(v):
                z+=1j**(1+i)
                if z in seen:return True
                seen.add(z)
        return False
    paths=[(list(p),) for n in range(1,7) for p in itertools.product([1,2,3],repeat=n)]
    paths.extend((rng.choices(range(1,8),k=rng.randrange(7,30)),) for _ in range(150))
    check(893,paths,"isSelfCrossing",crosses)
    def requests():
        for _ in range(95):
            n=rng.randint(1,24)
            urls=["http://ex.org/"+str(rng.randrange(15)) for i in range(n)]
            yield urls,rng.choices(range(n),k=rng.randint(0,32))
    check(894,requests(),"restore",lambda urls,indices:[urls[x] for x in indices])
    check(896,((y,m) for y in [1583,1600,1700,1800,1900,1999,2000,2001,2024,2100,2400,9999] for m in range(1,13)),
          "numberOfDays",lambda y,m:calendar.monthrange(y,m)[1])


def ranks_895_897_898_899(check):
    from .support import arrays,subsets
    from itertools import permutations
    table=[0]
    for x in range(1,1001):
        choices=[x-1]
        if x%2==0:
            choices.append(x//2)
        if x%3==0:
            choices.append(x//3)
        table.append(1+min(table[j] for j in choices))
    check(895,((n,) for n in range(1,1001)),"minDays",lambda n:table[n])
    def peak(p):
        return any(all(x<y for x,y in zip(p[:i],p[1:i+1])) and
                   all(x>y for x,y in zip(p[i:],p[i+1:])) for i in range(1,len(p)-1))
    def mountain(a):
        return min(len(a)-len(p) for p in subsets(a) if peak(p))
    check(897,((a,) for a, in arrays((1,2,3),6,3)
               if any(peak(p) for p in subsets(a) if len(p)==3)),"minimumMountainRemovals",mountain)
    def subwords(a):
        return [s for s in a if any(s in t for t in a if t!=s)]
    check(898,((list(p),) for n in range(1,5) for p in permutations(["a","b","aba","baa","aa","baba","ab"],n)),"stringMatching",subwords)
    def factor(n,k):
        candidates=sorted({a for a in range(1,n+1) if n%a==0})
        return candidates[k-1] if len(candidates)>=k else -1
    check(899,((n,k) for n in range(1,201) for k in range(1,18)),"kthFactor",factor)


def cases(check):
    ranks_891_900(check)
    ranks_892_893_894_896(check)
    ranks_895_897_898_899(check)
