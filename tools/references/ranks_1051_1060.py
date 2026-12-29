"""Independent checks for CodeTop ranks 1051–1060."""


def ranks_1051_1054_1058(check):
    from .support import words
    from itertools import product
    from collections import Counter
    def eliminate(n):
        items=list(range(1,n+1))
        while len(items)>1:items=items[1::2][::-1]
        return items[0]
    check(1051,((n,) for n in range(1,601)),"lastRemaining",eliminate)
    def awesome(s):
        return max(j-i for i in range(len(s)) for j in range(i+1,len(s)+1) if sum(v%2 for v in Counter(s[i:j]).values())<=1)
    check(1054,((s,) for s in words("019",6,1)),"longestAwesome",awesome)
    def expand(text):
        def parse(s):
            if not s:return {""}
            if s[0]!="{":return {s[0]+u for u in parse(s[1:])}
            d=0
            start=1
            out=set()
            for i,x in enumerate(s):
                if x=="{":d+=1
                if x=="}":d-=1
                if (d==1 and x==",") or d==0:
                    out.update(parse(s[start:i]))
                    start=i+1
                if d==0:break
            return {v+u for u in parse(s[start:]) for v in out}
        return sorted(parse(text))
    parts=("a","abc","{x,y}","{x,x,z}","{a,{bc,de}}","{{a,b},a{c,d}}")
    check(1058,(("".join(p),) for p in product(parts,repeat=3) if "".join(p).count(",")<=8 and len("".join(p))<=40),"braceExpansionII",expand)


def ranks_1052_1057_1059(check):
    from .support import words, traverse, search_trees
    import random
    check(1052,((s,) for s in words("a !",6)),"countSegments",lambda s:len(s.split()))
    def tables():
        gen=random.Random(1057)
        for n in range(13):
            for _ in range(35):
                ids=gen.sample(range(1,200),n)
                managers=[gen.choice([0]+ids[:i]) for i in range(n)]
                names=gen.choices(["Joe","Bob","Sam"],k=n)
                wages=gen.choices(range(-3,5),k=n)
                order=gen.sample(range(n),n)
                yield tuple([col[i] for i in order] for col in (ids,names,wages,managers))
    def earned(ids,names,wages,managers):
        table=dict(zip(ids,wages))
        return [s for i,s,w,m in sorted(zip(ids,names,wages,managers)) if m and w>table[m]]
    check(1057,tables(),"aboveManager",earned)
    def verify(name,solve,args):
        old=list(traverse(args[0],"LNR"))
        h=solve(*args)
        out=[]
        for v in old:
            assert h is v and h.left is None,name
            out.append(h.val)
            h=h.right
        assert h is None,name
        return out
    check(1059,((t,) for t in search_trees(7)),"convertBiNode",lambda t:sorted(v.val for v in traverse(t)),invoke=verify)


def ranks_1053_1055_1056_1060(check):
    import random
    rng = random.Random(1051)
    import datetime,itertools
    def weather(ids,ds,ts):
        dates=[datetime.date.fromisoformat(x) for x in ds]
        return sorted(ids[i] for i in range(len(ids)) if any((dates[i]-dates[j]).days==1 and ts[j]<ts[i] for j in range(len(ds))))
    weather_cases=[([8,9],["1999-12-31","2000-01-01"],[-2**31,2**31-1])]
    for _ in range(100):
        n=rng.randrange(32)
        ds=[str(datetime.date(2024,2,1)+datetime.timedelta(days=i)) for i in rng.sample(range(45),n)]
        weather_cases.append((rng.sample(range(-35,45),n),ds,[rng.randrange(-20,22) for _ in ds]))
    check(1053,weather_cases,"risingTemperature",weather)
    from decimal import Decimal
    def ranks(scores):
        unique=sorted(set(scores),reverse=True)
        return [f"{Decimal(s)/100:.2f} {i}" for i,s in enumerate(unique,1) for _ in range(scores.count(s))]
    cases_salary=[([2147483647,-2147483648,-1,0],)]+[(rng.choices(range(-20,31),k=rng.randrange(41)),) for _ in range(100)]
    check(1055,cases_salary,"rankScores",ranks)
    def nth(values,k):
        return next((str(x) for x in values if len({y for y in values if y>x})==k-1),"null")
    check(1056,[(v,k) for v, in cases_salary for k in {1,2,max(1,len(set(v))),len(set(v))+1}],"nthSalary",nth)
    def flowers(bed,n):
        empty=[i for i,x in enumerate(bed) if not x]
        for chosen in itertools.combinations(empty,n):
            occupied={i for i,x in enumerate(bed) if x} | set(chosen)
            if all(i+1 not in occupied for i in occupied):
                return True
        return False
    beds=[list(a) for n in range(1,9) for a in itertools.product(range(2),repeat=n) if all(not x or not y for x,y in zip(a,a[1:]))]
    check(1060,[(a,k) for a in beds for k in range(len(a)+1)],"canPlaceFlowers",flowers)


def cases(check):
    ranks_1051_1054_1058(check)
    ranks_1052_1057_1059(check)
    ranks_1053_1055_1056_1060(check)
