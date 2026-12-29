"""Independent checks for CodeTop ranks 1071–1080."""


def ranks_1071_1076_1077_1078(check):
    from .support import words, stack_sequences
    from .ranks_051_100 import minimums
    import itertools
    import random
    keypad={ch:str(key) for key,group in enumerate(("abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"),2) for ch in group}
    rng=random.Random(1071)
    def entries():
        for n in range(1,4):
            for digits in words("23456789",n,n):
                chosen="".join(rng.choice([ch for ch,k in keypad.items() if k==d]) for d in digits)
                pool=[chosen,chosen]+["".join(rng.choices(list(keypad),k=rng.randint(1,4))) for _ in range(12)]
                rng.shuffle(pool)
                yield digits,pool
    check(1071,entries(),"getValidT9Words",lambda num,pool:[w for w in pool if "".join(map(keypad.get,w))==num])
    ops=["a=2","ab=3","a=1","b=1","a","ab","b"]
    def recompute(seq):
        answers=[]
        for i,op in enumerate(seq):
            if "=" not in op:
                latest={}
                for old in reversed(seq[:i]):
                    key,eq,val=old.partition("=")
                    if eq and key[:len(op)]==op:
                        latest.setdefault(key,int(val))
                answers.append(sum(latest.values()))
        return answers
    check(1076,((list(seq),) for n in range(5) for seq in itertools.product(ops,repeat=n)),"simulate",recompute)
    def possible(n,left,right):
        for root in range(n):
            seen=set()
            stack=[root]
            while stack:
                v=stack.pop()
                if v in seen:
                    break
                seen.add(v)
                stack.extend(w for w in (left[v],right[v]) if w!=-1)
            else:
                if len(seen)==n:
                    return True
        return False
    def graphs():
        for n in range(1,4):
            for arc in itertools.product(range(-1,n),repeat=2*n):
                yield n,list(arc[:n]),list(arc[n:])
    check(1077,graphs(),"validateBinaryTreeNodes",possible)
    stream=stack_sequences([("3",),("1",),("-2147483648",)],[("min",),("top",)],[("pop",)],[],5)
    def run_min(name,solve,args):
        stack=solve.__self__.MinStack()
        out=[]
        for op in args[0]:
            if op=="pop":
                stack.pop()
            elif op=="min":
                out.append(stack.min())
            elif op=="top":
                out.append(stack.top())
            else:
                stack.push(int(op))
        assert out==solve(*args),name
        return out
    check(1078,((a,) for a in stream),"simulate",minimums,invoke=run_min)


def ranks_1072_1074_1079(check):
    from .support import arrays
    from itertools import combinations_with_replacement,permutations
    def effort(tasks):
        def fixed(seq):
            spent=need=0
            for a,b in seq:
                need=max(need,b+spent)
                spent+=a
            return need
        return min(fixed(p) for p in permutations(tasks))
    choices=[(1,1),(1,3),(2,2),(2,5),(4,5)]
    check(1072,(([list(t) for t in tasks],) for n in range(1,6) for tasks in combinations_with_replacement(choices,n)),"minimumEffort",effort)
    check(1074,arrays((1,2,3),6,1),"numOfSubarrays",lambda a:sum(sum(a[i:j])%2 for i in range(len(a)) for j in range(i+1,len(a)+1)))
    def chunks(a):
        best=1
        for mask in range(1<<(len(a)-1)):
            cuts=[0]+[i for i in range(1,len(a)) if mask>>(i-1)&1]+[len(a)]
            out=[]
            for l,r in zip(cuts,cuts[1:]):out.extend(sorted(a[l:r]))
            if out==sorted(a):best=max(best,len(cuts)-1)
        return best
    check(1079,arrays((0,1,3),6,1),"maxChunksToSorted",chunks)


def ranks_1073_1075_1080(check):
    import random
    rng = random.Random(1071)
    def arrange(s):
        words=s.lower().split()
        return " ".join(w for size in range(1,len(s)+1) for w in words if len(w)==size).capitalize()
    sentences=[(" ".join("".join(rng.choices("abc",k=rng.randrange(1,8))) for _ in range(rng.randint(1,8))).capitalize(),) for _ in range(100)]
    check(1073,sentences,"arrangeWords",arrange)
    import itertools
    def seats(row):
        return max(min(abs(i-j) for j,y in enumerate(row) if y) for i,x in enumerate(row) if not x)
    seat_cases=[(list(a),) for n in range(2,10) for a in itertools.product(range(2),repeat=n) if 0<sum(a)<n]
    check(1075,seat_cases,"maxDistToClosest",seats)
    def overlap(a,b):
        n=len(a)
        p={(i,j) for i,row in enumerate(a) for j,x in enumerate(row) if x}
        q={(i,j) for i,row in enumerate(b) for j,x in enumerate(row) if x}
        return max(len({(r+i,c+j) for r,c in p}&q) for i in range(-n,n+1) for j in range(-n,n+1))
    images=[[[a,b],[c,d]] for a,b,c,d in itertools.product(range(2),repeat=4)]
    def image(n):
        return [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
    check(1080,list(itertools.product(images,repeat=2))+[(image(n),image(n)) for n in range(1,7) for _ in range(15)],"largestOverlap",overlap)


def cases(check):
    ranks_1071_1076_1077_1078(check)
    ranks_1072_1074_1079(check)
    ranks_1073_1075_1080(check)
