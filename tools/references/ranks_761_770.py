"""Independent checks for CodeTop ranks 761–770."""


def ranks_761_763_764_765(check):
    from collections import Counter
    from itertools import product
    from .support import arrays, matrices, subsets, words


    def labels(a,b,k,limit):
        return max(sum(a[i] for i in s) for s in subsets(range(len(a)))
                   if len(s)<=k and max(Counter(b[i] for i in s).values(),default=0)<=limit)


    def paint(a):
        return min(sum(row[c] for row,c in zip(a,cols)) for cols in product(range(len(a[0])),repeat=len(a))
                   if all(x!=y for x,y in zip(cols,cols[1:])))


    def columns(lines):
        n = len(lines[0])
        return min(n-len(s) for s in subsets(range(n))
                   if all([w[j] for j in s]==sorted(w[j] for j in s) for w in lines))

    check(761,((list(a),list(b),k,d) for a,b,k,d in product(product((0,2,5),repeat=4),
          product((0,1),repeat=4),range(1,5),(1,2))),"largestValsFromLabels",labels)
    check(763,matrices(((1,1),(2,3),(3,2),(3,3)),(1,4)),"minCostII",paint)
    check(764,arrays((-5,0,1,8),5,1),"minMoves2",lambda a:min(sum(abs(x-y) for x in a) for y in a))
    check(765,((list(a),) for n in range(1,5) for a in product(words("ab",n,n),repeat=3)),
          "minDeletionSize",columns)


def ranks_762_769_770(check):
    import random
    rng = random.Random(761)
    import itertools
    def sorts(a,flips):
        if len(flips)>10*len(a):
            return False
        for k in flips:
            if not 1<=k<=len(a):
                return False
            a=a[:k][::-1]+a[k:]
        return a==sorted(a)
    check(762,((list(p),) for n in range(1,7) for p in itertools.permutations(range(1,n+1))),"pancakeSort",lambda a:a,equivalent=sorts)
    def snake(w,h,food,moves):
        body=[0j]
        targets=[complex(r,c) for r,c in food]
        result=[]
        for d in moves:
            head=body[0]+dict(U=-1,D=1,L=-1j,R=1j)[d]
            grow=bool(targets and targets[0]==head)
            rest=body if grow else body[:-1]
            if head in rest or not (0<=head.real<h and 0<=head.imag<w):
                break
            if grow:
                targets.pop(0)
            body=[head]+rest
            result.append(len(body)-1)
        return result+[-1]*(len(moves)-len(result))
    check(769,((rng.randint(2,6),rng.randint(2,6),[[0,1],[1,1]],"RD"+"".join(rng.choices("UDLR",k=15))) for _ in range(80)),
          "snakeGame",snake)
    check(770,((rng.choices(range(25),k=rng.randint(1,18)),) for _ in range(100)), "longestWPI",
          lambda a:max((j-i for i in range(len(a)) for j in range(i+1,len(a)+1) if 2*sum(x>8 for x in a[i:j])>j-i),default=0))


def ranks_766_767_768(check):
    import random
    from .support import words
    rng=random.Random(766)
    def valid():
        yield "1"
        for s in words("()",10,1):
            ds=[s[:i].count("(")-s[:i].count(")") for i in range(len(s)+1)]
            if min(ds)>=0 and ds[-1]==0:
                yield "1".join(s)
    def depth(s):
        return max(s[:i].count("(")-s[:i].count(")") for i in range(len(s)+1))
    check(766, ((s,) for s in valid()),"maxDepth",depth)
    def plates(n,ops):
        groups=[[] for _ in ops]
        out=[]
        for op,x in ops:
            if op==1:
                next(g for g in groups if len(g)<n).append(x)
            elif op==0:
                out.append(next((g.pop() for g in reversed(groups) if g),-1))
            else:
                out.append(groups[x].pop() if x<len(groups) and groups[x] else -1)
        return out
    check(767,((rng.randint(1,4),rng.choices([[0,0],[1,3],[1,8],[1,5],[2,0],[2,2],[2,8]],k=45)) for _ in range(250)),"simulate",plates)
    def linked(ops):
        a=[]
        out=[]
        for op,i,v in ops:
            if op==0:
                out.append(a[i] if i<len(a) else -1)
            elif op==1:
                a.insert(0,v)
            elif op==2:
                a.append(v)
            elif op==3 and i<=len(a):
                a.insert(i,v)
            elif op==4 and i<len(a):
                del a[i]
        return out
    def program():
        actions=[[0,0,0],[1,0,1],[2,0,2],[3,1,5],[4,0,0],[4,1,0],[3,3,7],[0,2,0]]
        return rng.choices(actions,k=32)+[[0,i,0] for i in range(24)]
    check(768, ((program(),) for _ in range(200)), "simulate",linked)


def cases(check):
    ranks_761_763_764_765(check)
    ranks_762_769_770(check)
    ranks_766_767_768(check)
