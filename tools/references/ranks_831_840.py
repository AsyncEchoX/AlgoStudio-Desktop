"""Independent checks for CodeTop ranks 831–840."""


def ranks_831_833_839_840(check):
    import random
    rng = random.Random(831)
    import itertools
    check(831,(([[rng.randint(-2147483648,2147483647) for j in range(n)] for i in range(m)],) for n in range(1,9) for m in range(1,9)),
          "transpose",lambda a:list(map(list,zip(*a))))
    def ring(a):
        for i in range(len(a)):
            seen={}
            u=i
            while u not in seen and a[i]*a[u]>0:
                seen[u]=len(seen)
                u=(u+a[u])%len(a)
            if u in seen and len(seen)-seen[u]>1:return True
        return False
    rings=[(list(t),) for n in range(1,6) for t in itertools.product([-2,-1,1,2],repeat=n)]
    rings.extend((rng.choices([-2147483648,2147483647,-5,7],k=rng.randint(1,36)),) for _ in range(100))
    check(833,rings,"circularArrayLoop",ring)
    check(839,[(n,k) for n in range(1,27) for k in range(1,n+1)]+[(2147483647,k) for k in (1,2,1073741824,2147483646,2147483647)],
          "firstBadVersion",lambda n,k:k)
    def bus(lines,s,t):
        here={s}
        for distance in range(len(lines)+1):
            if t in here:return distance
            here=here.union(*(set(line) for line in lines if here.intersection(line)))
        return -1
    check(840,(([rng.choices(range(10),k=rng.randint(1,7)) for _ in range(rng.randrange(9))],rng.randrange(11),rng.randrange(11)) for _ in range(155)),
          "numBusesToDestination",bus)


def ranks_832_834_837_838(check):
    import itertools as it
    from .support import trees,paths,arrays
    from .ranks_051_100 import mirror
    from statistics import mean
    check(832, ((t,) for t in trees(5,alphabet=(0,1))), "isSymmetric",lambda t:paths(t)==mirror(t))
    def averages(t):
        p=paths(t)
        return [mean(v for k,v in p.items() if len(k)==d) for d in sorted(set(map(len,p)))]
    check(834,((t,) for t in trees(4,alphabet=(-2**31,0,2**31-1))),"averageOfLevels",averages)
    check(837,arrays((1,5,9),6,1),"replaceElements",lambda a:[max(a[i+1:],default=-1) for i in range(len(a))])
    def singles():
        for sample in ([0,-2**31,1,1,-1,-1],[3,3,9,5],[2**31-1,-1],[1,2,5,5,4,4]):
            for p in sorted(set(it.permutations(sample))):
                yield (list(p),)
    check(838,singles(),"singleNumber",lambda a:sorted(x for x in a if a.count(x)==1),normalize=sorted)


def ranks_835_836(check):
    from .support import arrays,subsets
    from itertools import product
    check(835,arrays((0,1,3,8,10000),5,1),"sortByBits",lambda a:sorted(a,key=lambda x:(bin(x).count('1'),x)))
    def minimum(target,start,stations):
        for selected in subsets(stations):
            fuel=start
            last=0
            for pos,amount in selected:
                fuel-=pos-last
                if fuel<0:
                    break
                fuel+=amount
                last=pos
            else:
                if fuel>=target-last:
                    return len(selected)
        return -1
    def roads():
        for n in range(6):
            for amounts in product((1,2,5),repeat=n):
                for start in range(7):
                    yield 2*n+2,start,[[2*i+2,x] for i,x in enumerate(amounts)]
        yield 1000000000,900000000,[[1,1000000000],[2,1000000000]]
    check(836,roads(),"minRefuelStops",minimum)


def cases(check):
    ranks_831_833_839_840(check)
    ranks_832_834_837_838(check)
    ranks_835_836(check)
