"""Independent checks for CodeTop ranks 701–710."""


def ranks_701_708_710(check):
    from .support import arrays,linked,nodes
    import itertools as it
    def swap(name,method,args):
        result=method(*args)
        assert result is args[0]
        return result
    check(701, ((list(a),) for a in it.product((-2**31,-7,-1,0,1,9,2**31-1),repeat=2)),
          "swapNumbers",lambda a:a[::-1],invoke=swap)
    check(708, [*arrays((0,1),9,1),([1]*30,)],"getDecimalValue",lambda a:int("".join(map(str,a)),2),
          arguments=lambda a:(linked(a[0]),))
    def partition(name,method,args):
        before=nodes(args[0])
        out=nodes(method(*args))
        assert out==sorted(before,key=lambda n:n.val>=args[1])
        return [n.val for n in out]
    check(710, ((a,x) for a, in arrays() for x in (-1,0,1)),"partition",
          lambda a,x:sorted(a,key=lambda v:v>=x),arguments=lambda a:(linked(a[0]),a[1]),invoke=partition)


def ranks_702_703_709(check):
    import random
    rng = random.Random(701)
    import itertools
    def pairs():
        for _ in range(110):
            n = rng.randint(2,16)
            yield rng.choices(range(25), k=n),rng.randint(1,n*(n-1)//2)
    check(702, pairs(), "smallestDistancePair", lambda a,k: sorted(abs(i-j) for i,j in itertools.combinations(a,2))[k-1])
    check(703, ((rng.choices(range(1,101),k=12),rng.choices(range(1,101),k=13),rng.randint(1,200)) for _ in range(100)),
          "breakfastNumber", lambda a,b,x: sum(i+j<=x for i in a for j in b)%1000000007)
    def chunks(a):
        best = 1
        for mask in range(1<<(len(a)-1)):
            stops = [0] + [i+1 for i in range(len(a)-1) if mask>>i&1] + [len(a)]
            if [v for i,j in zip(stops,stops[1:]) for v in sorted(a[i:j])] == list(range(len(a))):
                best = max(best,len(stops)-1)
        return best
    check(709, ((list(p),) for n in range(1,7) for p in itertools.permutations(range(n))), "maxChunksToSorted", chunks)


def ranks_704_705_706_707(check):
    import itertools
    from collections import deque
    from .support import arrays, words


    def change(a,k):
        return min(max(b)-min(b) for b in itertools.product(*[(x-k,x+k) for x in a]))


    def repeat(a,b):
        return max(i for i in range(len(a)//len(b)+1) if b*i in a)


    def ugly(primes):
        seq = []
        for x in range(1,5001):
            v = x
            for p in primes:
                while v%p==0:
                    v //= p
            if v == 1:
                seq.append(x)
        return seq[:40]


    def replacement(n):
        todo = deque([(n,0)])
        seen = {n}
        while todo:
            x,d = todo.popleft()
            if x==1:
                return d
            for y in ((x-1,x+1) if x%2 else (x//2,)):
                if y not in seen:
                    seen.add(y)
                    todo.append((y,d+1))

    check(704,((a,k) for a, in arrays((0,2,7),5,1) for k in range(6)), "smallestRangeII",change)
    check(705,itertools.product(words("ab",6,1),words("ab",3,1)), "maxRepeating",repeat)
    seqs = {p:ugly(p) for size in range(1,5) for p in itertools.combinations((2,3,5,7,11),size)}
    check(706,((i,list(p)) for p,s in seqs.items() for i in range(1,len(s)+1)), "nthSuperUglyNumber",
          lambda i,p:seqs[tuple(p)][i-1])
    check(707,((n,) for n in range(1,4097)), "integerReplacement",replacement)


def cases(check):
    ranks_701_708_710(check)
    ranks_702_703_709(check)
    ranks_704_705_706_707(check)
