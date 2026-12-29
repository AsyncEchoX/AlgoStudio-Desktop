"""Independent checks for CodeTop ranks 741–750."""


def ranks_741_745_746_748_749(check):
    import random
    rng = random.Random(741)
    import ipaddress
    def meals(n):
        expected=[]
        for p in range(5):
            take=[[p,i,1] for i in (1,2)]
            release=[[p,i,2] for i in (1,2)]
            expected += (take+[[p,0,3]]+release)*n
        return expected
    check(741, ((n,) for _ in range(4) for n in range(1,5)), "dine", meals)
    def bounded(s):
        z=0j
        direction=1j
        seen=set()
        for _ in range(9):
            if (z,direction) in seen:
                return True
            seen.add((z,direction))
            for op in s:
                if op=="G":
                    z+=direction
                else:
                    direction*=1j if op=="L" else -1j
        return False
    check(745, (("".join(rng.choices("GLR",k=rng.randint(1,30))),) for _ in range(100)), "isRobotBounded", bounded)
    addresses=[(0,1000),(2**32-1,1),(2**32-1000,1000),(2**31-1,100)]
    addresses += [(rng.randrange(2**32-1000),rng.randint(1,1000)) for _ in range(110)]
    check(746,addresses,"ipToCIDR",lambda a,n:list(map(str,ipaddress.summarize_address_range(ipaddress.IPv4Address(a),ipaddress.IPv4Address(a+n-1)))))
    def networks():
        for _ in range(72):
            n=rng.randint(1,8)
            a=[[rng.randrange(2) for _ in range(n)] for _ in range(n)]
            yield a,
            k=rng.randrange(n)
            for i in range(n):
                a[i][k]=1
                a[k][i]=0
            yield a,
    def celebrity(a):
        for i in range(len(a)):
            if all(a[j][i] and not a[i][j] for j in range(len(a)) if i!=j):
                return i
        return -1
    check(748, networks(), "findCelebrity", celebrity)
    check(749, ((rng.choices([-2**31,-2,-1,0,1,2,2**31-1],k=rng.randrange(33)),) for _ in range(100)),
          "secondHighestSalary", lambda a:str(max(set(a)-{max(a)})) if len(set(a))>1 else "null")


def ranks_742_750(check):
    import itertools as it
    from .support import arrays
    check(742,arrays((1,2,4),6,2),"maxProduct",lambda a:max((x-1)*(y-1) for x,y in it.combinations(a,2)))
    check(750, ((a,) for a, in arrays(stop=6,start=2) if len(a)%2==0), "distributeCandies",
          lambda a:max(len(set(b)) for b in it.combinations(a,len(a)//2)))


def ranks_743_744_747(check):
    from itertools import product,combinations
    from .support import arrays


    def shortest(a,b):
        return next(([i,i+w-1] for w in range(1,len(a)+1) for i in range(len(a)-w+1)
                     if set(b)<=set(a[i:i+w])),[])

    check(743,((n,) for n in range(97)), "countBits",lambda n:[bin(i).count("1") for i in range(n+1)])
    check(744,((a,list(b)) for a, in arrays(stop=5,start=1) for n in range(1,4)
               for b in combinations((-1,0,1),n)), "shortestSeq",shortest)
    check(747,product(range(64),repeat=2), "hammingDistance",
          lambda x,y:sum(a!=b for a,b in zip(f"{x:031b}",f"{y:031b}")))


def cases(check):
    ranks_741_745_746_748_749(check)
    ranks_742_750(check)
    ranks_743_744_747(check)
