"""Independent checks for CodeTop ranks 1031–1040."""


def ranks_1031_1033_1037_1038(check):
    import random
    rng = random.Random(1031)
    def guess_number(_,fn,t):
        n,target=t
        guesses = []
        def oracle(x):
            assert 1<=x<=n and len(guesses)<31
            guesses.append(x)
            return (target>x)-(target<x)
        got = fn(n,oracle)
        assert guesses[-1]==target
        return got
    cases_n = [(n,x) for n in range(1,25) for x in range(1,n+1)]
    cases_n += [(2**31-1,x) for x in (1,2,2**30,2**31-1,2**31-2)]
    check(1031,cases_n,"guessNumber",lambda n,target:target,invoke=guess_number)
    import string
    def rev(s):
        letters = iter(x for x in reversed(s) if x in string.ascii_letters)
        return "".join(next(letters) if x in string.ascii_letters else x for x in s)
    alphabet = "".join(chr(i) for i in range(33,123) if i!=34)
    check(1033,[("".join(rng.choices(alphabet,k=rng.randint(1,64))),) for _ in range(120)],"reverseOnlyLetters",rev)
    def guess_word(_,fn,t):
        words,secret,limit=t
        known=set(words)
        calls=[]
        def oracle(w):
            assert w in known and len(calls)<limit
            calls.append(w)
            return sum(a==b for a,b in zip(secret,w))
        res=fn(list(words),limit,oracle)
        assert calls and calls[-1]==secret
        return res
    import itertools
    universe=["".join(t) for t in itertools.product("abc",repeat=6)]
    examples=[]
    for _ in range(24):
        ws=rng.sample(universe,rng.randint(1,10))
        examples.extend((ws,w,10) for w in ws)
    ws=[c*6 for c in "abcdefghij"]
    examples.extend((ws,w,10) for w in ws)
    check(1037,examples,"findSecretWord",lambda ws,w,l:w,invoke=guess_word)
    def folders(names):
        occupied = []
        for base in names:
            suffix = 0
            while (base if not suffix else f"{base}({suffix})") in occupied:
                suffix+=1
            occupied.append(base if not suffix else f"{base}({suffix})")
        return occupied
    seeds=["a","b","a(01)","a(3)","a(","a(1)","a(1)(1)","a()","a(2)","b(0)"]
    check(1038,[(["x"]*32,)] + [(rng.choices(seeds,k=rng.randint(1,32)),) for _ in range(100)],"getFolderNames",folders)


def ranks_1032_1034_1035(check):
    import itertools, bisect
    from .support import traverse
    def measure(t):
        return 0 if t is None else 1+max(measure(t.left),measure(t.right))
    check(1032,((list(range(-i,i,2)),) for i in range(32)),"sortedArrayToBST",lambda a:(a,len(a).bit_length()),
          normalize=lambda t:([v.val for v in traverse(t,"LNR")],measure(t)))
    def teams():
        for n in range(1,7):
            for links in itertools.product(*(range(i) for i in range(1,n))):
                for sign in [1,-1]:
                    manager=[-1,*links] if sign==1 else [n-1-x for x in reversed(links)]+[-1]
                    yield n,manager.index(-1),manager,[((i+1)*3)%7 if i in manager else 0 for i in range(n)]
    def elapsed(n,head,m,d):
        at={head:0}
        while len(at)<n:
            at.update({i:at[m[i]]+d[m[i]] for i in range(n) if m[i] in at})
        return max(at.values())
    check(1034,teams(),"numOfMinutes",elapsed)
    total=list(itertools.accumulate(range(1,65537)))
    check(1035,((v,) for v in itertools.chain(range(1,1600),[2147483647],(t+d for t in total[5::347] for d in (-1,0,1)))),"arrangeCoins",lambda v:bisect.bisect_right(total,v))


def ranks_1036_1039_1040(check):
    from itertools import combinations,combinations_with_replacement,permutations,product
    from .support import arrays
    def dot(a,b):
        return max(sum(x*y for x,y in zip(l,r)) for k in range(1,min(len(a),len(b))+1) for l in combinations(a,k) for r in combinations(b,k))
    vals=[a for a, in arrays((-2,0,1),3,1)]
    check(1036,product(vals,repeat=2),"maxDotProduct",dot)
    check(1039,((list(a),) for n in range(1,8) for a in combinations_with_replacement(range(1,6),n)),"getSumAbsoluteDifferences",lambda a:[sum(abs(x-y) for y in a) for x in a])
    def inv(a):
        return sum(x>y for x,y in combinations(a,2))==sum(x>y for x,y in zip(a,a[1:]))
    check(1040,((list(a),) for n in range(1,7) for a in permutations(range(n))),"isIdealPermutation",inv)


def cases(check):
    ranks_1031_1033_1037_1038(check)
    ranks_1032_1034_1035(check)
    ranks_1036_1039_1040(check)
