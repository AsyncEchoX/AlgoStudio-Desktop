"""Independent checks for CodeTop ranks 921–930."""


def ranks_921_926_927_929(check):
    import itertools as it
    from .support import words
    def can(s):
        return min(sum(p[i]!=p[-1-i] for i in range(len(p)//2)) for p in it.permutations(s))
    def queries():
        for s in words("abc",4,1):
            yield s,[[i,j,k] for i in range(len(s)) for j in range(i,len(s)) for k in (0,1)]
    check(921,queries(),"canMakePaliQueries",lambda s,q:[can(s[i:j+1])<=k for i,j,k in q])
    def longest(a):
        return max(len(w) for n in range(len(a)+1) for p in it.combinations(a,n) if len(set(w:="".join(p)))==len(w))
    check(926,((list(a),) for n in range(1,5) for a in it.product(["ab","a","bc","dd","de"],repeat=n)),"maxLength",longest)
    def direct(n):
        val=0
        numbers=list(range(n,0,-1))
        for i in range(0,n,4):
            a,b,c,d=(numbers[i:i+4]+[1,1,1,0])[:4]
            block=a*(b if i+1<n else 1)//(c if i+2<n else 1)
            val+=(block if i==0 else -block)+(d if i+3<n else 0)
        return val
    check(927,((n,) for n in range(1,101)),"clumsy",direct)
    check(929,((s,) for s in words("abc",6,1)),"maxLengthBetweenEqualCharacters",lambda s:max(s.rfind(c)-s.index(c)-1 for c in set(s)))


def ranks_922_925_928(check):
    import random
    rng = random.Random(921)
    check(922,((sorted(rng.sample(range(-20,40),rng.randrange(1,36))),) for _ in range(115)),
          "fixedPoint",lambda a:min((i for i,x in enumerate(a) if x==i),default=-1))
    def history(home,ops,args):
        a=[home]
        i=0
        result=[]
        for op,x in zip(ops,args):
            if op=="visit":
                a=a[:i+1]+[x]
                i+=1
            else:
                i=max(0,min(len(a)-1,i+int(x)*(1 if op=="forward" else -1)))
                result.append(a[i])
        return result
    def visits():
        for _ in range(99):
            ops=rng.choices(["visit","back","forward"],k=rng.randrange(29))
            yield "home",ops,[rng.choice(["hub","home","wiki"]) if x=="visit" else str(rng.randint(1,4)) for x in ops]
    check(925,visits(),"browserHistory",history)
    import statistics
    def subway(n,ops):
        result=[]
        for i,(op,a,b,t) in enumerate(ops):
            if op!=2:continue
            trips=[]
            for j,(kind,id,y,stop) in enumerate(ops[:i]):
                if kind==1 and y==b:
                    start=next(r for r in ops[:j][::-1] if r[0]==0 and r[1]==id)
                    if start[2]==a:trips.append(stop-start[3])
            result.append(statistics.mean(trips))
        return result
    def travel():
        for _ in range(80):
            ops=[]
            t=0
            for i in range(rng.randrange(6)):
                a,b=rng.choices(range(4),k=2)
                t+=rng.randint(0,3)
                ops.extend([[0,1,a,t],[0,2,b,t]])
                t+=rng.randint(1,60)
                ops.extend([[1,1,b,t],[2,a,b,0],[1,2,a,t],[2,b,a,0]])
            yield 4,ops
    check(928,travel(),"underground",subway,equivalent=lambda a,b:len(a)==len(b) and all(abs(x-y)<=1e-6 for x,y in zip(a,b)))


def ranks_923_924_930(check):
    from .support import arrays,spans,words
    from itertools import product
    def triples(a):
        return sum((x&y&z)==0 for x,y,z in product(a,repeat=3))
    check(923,list(arrays((0,1,2,3),4,1))+[([65535,0,13],),([65535,0],),([65535,65535],)],"countTriplets",triples)
    check(924,((s,) for s in words("abc",7,1)),"lastSubstring",lambda s:max(spans(s)))
    def sell(a,k):
        values=sorted((p for v in a for p in range(1,v+1)),reverse=True)
        return sum(values[:k])%1000000007
    check(930,((a,k) for a, in arrays((1,2,4),4,1) for k in range(1,sum(a)+1)),"maxProfit",sell)


def cases(check):
    ranks_921_926_927_929(check)
    ranks_922_925_928(check)
    ranks_923_924_930(check)
