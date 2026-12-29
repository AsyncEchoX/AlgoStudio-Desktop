"""Independent checks for CodeTop ranks 721–730."""


def ranks_721_724_725_727_729(check):
    import itertools as it
    from .support import words, paths, traverse, search_trees
    from .ranks_001_050 import cycle,entry
    def possible(a,b):
        return any(a[:i]+a[j]+a[i+1:j]+a[i]+a[j+1:]==b for i,j in it.combinations(range(len(a)),2))
    check(721,it.product(words("ab",5,1),repeat=2),"buddyStrings",possible)
    def absolute(t):
        paths=[]
        result=[]
        for s in t.splitlines():
            name=s.lstrip(chr(9))
            paths=paths[:len(s)-len(name)]+[name]
            if "." in name:
                result.append("/".join(paths))
        return max(map(len,result),default=0)
    check(724, ((f"a\n\t{a}\n\t\t{b}\n\t{c}\nx.a",) for a in words("ab",3,1) for b,c in it.product(("c","f.c","long.a"),repeat=2)),"lengthLongestPath",absolute)
    cases={tuple(x.val+3 for x in traverse(t)):{k:v+3 for k,v in paths(t).items()} for t in search_trees(6,1)}
    check(725, ((list(a),) for a in cases),"bstFromPreorder",lambda a:cases[tuple(a)],normalize=paths)
    check(727, ((n,j) for n in range(18) for j in range(-1,n)), "detectCycle",lambda n,j:j,arguments=cycle,observe=entry)
    def closest(w,p,q):
        return [min(abs(i-j) for i,a in enumerate(w) for j,b in enumerate(w) if (a,b)==(x,y)) for x,y in zip(p,q)]
    check(729, ((list("abc"+s),list("abc"),list("bca")) for s in words("abc",4)),"distances",closest)


def ranks_722_728_730(check):
    import random
    rng = random.Random(721)
    check(722, ((n,) for n in range(1,21)), "zeroEvenOdd", lambda n: "".join("0"+str(i) for i in range(1,n+1)))
    import itertools
    def rain(a):
        states = {frozenset()}
        for x in a:
            if x:
                states = {lakes | {x} for lakes in states if x not in lakes}
            else:
                states |= {lakes - {y} for lakes in states for y in lakes}
        return a,bool(states)
    def legal(problem,schedule):
        a,possible = problem
        if not possible:
            return schedule == []
        lakes=set()
        if len(a)!=len(schedule):
            return False
        for x,y in zip(a,schedule):
            if x:
                if x in lakes or y!=-1:
                    return False
                lakes.add(x)
            elif y>0:
                lakes.discard(y)
            else:
                return False
        return True
    check(728, ((list(a),) for a in itertools.product(range(3),repeat=6)), "avoidFlood", rain, equivalent=legal)
    def sheets():
        for _ in range(110):
            ops=[]
            order=rng.sample(range(9),9)
            for j in range(10):
                pos=rng.randrange(9)
                i=order[pos]
                if pos and rng.random()<.55:
                    ops.append([2,i,*rng.choices(order[:pos],k=rng.randint(1,3))])
                elif rng.random()<.7:
                    ops.append([0,i,rng.randint(-100,100)])
                else:
                    ops.append([1,i])
            yield 3,3,ops
    def excel(h,w,cmds):
        rules=[0]*(h*w)
        def value(i):
            rule=rules[i]
            return sum(value(j) for j in rule) if isinstance(rule,list) else rule
        out=[]
        for op,i,*args in cmds:
            if op==0:
                rules[i]=args[0]
            else:
                if op==2:
                    rules[i]=args
                out.append(value(i))
        return out
    check(730, sheets(), "excel", excel)


def ranks_723_726(check):
    import itertools
    import re


    def expansion(s):
        groups = re.findall(r"[a-z]|[{][^}]+[}]",s)
        return sorted("".join(v) for v in itertools.product(*(g.strip("{}").split(",") for g in groups)))


    def area(points):
        return max(abs(x*(v-b)+u*(b-y)+a*(y-v))/2
                   for (x,y),(u,v),(a,b) in itertools.combinations(points,3))

    check(723,(("".join(s),) for n in range(1,6)
               for s in itertools.product(("a","{x}","{a,b}","{z,y}"),repeat=n)),"expand",expansion)
    pts = itertools.product((-2,0,1,3),repeat=2)
    check(726,((list(map(list,p)),) for p in itertools.combinations(pts,4)), "largestTriangleArea",area)


def cases(check):
    ranks_721_724_725_727_729(check)
    ranks_722_728_730(check)
    ranks_723_726(check)
