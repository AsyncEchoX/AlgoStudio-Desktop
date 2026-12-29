"""Independent checks for CodeTop ranks 1141–1150."""


def ranks_1141_1146_1150(check):
    import random
    rng = random.Random(1141)
    import datetime,collections
    def new(ids,t,ds):
        seen=set()
        result=collections.Counter()
        for day,kind,user in sorted(zip(ds,t,ids)):
            if kind==0 and user not in seen:
                seen.add(user)
                if "2019-04-01"<=day<="2019-06-30":
                    result[day]+=1
        return [f"{d} {v}" for d,v in sorted(result.items())]
    dates=[str(datetime.date(2019,4,1)+datetime.timedelta(days=i)) for i in [-1,0,1,22,89,90,91]]
    check(1141,[(rng.choices(range(1,11),k=n),rng.choices([0,0,0,1,2,3,4],k=n),rng.choices(dates,k=n)) for n in range(37) for _ in range(3)],"newUsers",new)
    def bomb(a):
        best=0
        for i,row in enumerate(a):
            for j,v in enumerate(row):
                if v!="0":continue
                hits=0
                for r,cells in enumerate(a):
                    for c,x in enumerate(cells):
                        if x!="E":continue
                        if r==i and "W" not in row[min(j,c):max(j,c)]:hits+=1
                        if c==j and all(a[h][j]!="W" for h in range(min(i,r),max(i,r))):hits+=1
                best=max(best,hits)
        return best
    check(1146,[([rng.choices("0WE",k=n) for _ in range(m)],) for m in range(1,9) for n in range(1,9) for _ in range(2)],"maxKilledEnemies",bomb)
    def median(ids,company,salary):
        from collections import deque
        result=[]
        for key in sorted(set(company)):
            rows=deque(sorted((s,i) for i,c,s in zip(ids,company,salary) if c==key))
            while len(rows)>2:
                rows.popleft()
                rows.pop()
            result.extend(f"{i} {key} {s}" for s,i in rows)
        return result
    check(1150,[(rng.sample(range(1,100),n),rng.choices(["a","A","Ax","B"],k=n),rng.choices(range(-3,4),k=n)) for n in range(33) for _ in range(4)],"medianSalary",median)


def ranks_1142_1144_1149(check):
    from .support import arrays
    from itertools import product
    from collections import Counter
    from functools import lru_cache
    @lru_cache(None)
    def counts(n,m):
        result=Counter()
        for a in product(range(1,m+1),repeat=n):
            result[sum(x>max(a[:i],default=0) for i,x in enumerate(a))]+=1
        return result
    check(1142,((n,m,k) for n in range(1,7) for m in range(1,6) for k in range(n+1)),"numOfArrays",lambda n,m,k:counts(n,m)[k])
    @lru_cache(None)
    def game(a):
        result=0
        for i in range(1,len(a)):
            x,y=a[:i],a[i:]
            for p,q in ((x,y),(y,x)):
                if sum(p)<=sum(q):result=max(result,sum(p)+game(p))
        return result
    check(1144,arrays((1,2,4),7,1),"stoneGameV",lambda a:game(tuple(a)))
    def water(a):
        return sum(min(max(a[:i+1]),max(a[i:]))-x for i,x in enumerate(a))
    check(1149,arrays((0,1,3),6,0),"trap",water)


def ranks_1143_1145_1147_1148(check):
    from .support import trees,paths,arrays
    import itertools,random
    def possible(bits):
        if len(bits)==1:
            return bits==[0]
        if not bits:
            return False
        return possible(bits[2:] if bits[0] else bits[1:])
    check(1143,((a+[0],) for a, in arrays((0,1),9)),"isOneBitCharacter",possible)
    rng=random.Random(1145)
    def scenarios():
        for _ in range(128):
            seq=[["mkdir","/a/b",""],["mkdir","/ab",""],["ls","/",""]]
            files=["/f","/a/f","/a/b/k","/ab/f"]
            for f in files:
                seq.append(["add",f,"hi"])
            for i in range(16):
                op=rng.choice(["ls","read","add"])
                path=rng.choice(files+["/","/a","/ab","/a/b"] if op=="ls" else files)
                seq.append([op,path,"z" if op=="add" else ""])
            yield (seq,)
    def memory(seq):
        tree={}
        result=[]
        for op,path,text in seq:
            parts=path.strip("/").split("/") if path!="/" else []
            here=tree
            for name in parts[:-1]:
                here=here.setdefault(name,{})
            key=parts[-1] if parts else ""
            if op=="mkdir":
                here.setdefault(key,{})
            elif op=="add":
                here[key]=here.get(key,"")+text
            elif op=="read":
                result.append([here[key]])
            else:
                item=here[key] if key else tree
                result.append(sorted(item) if isinstance(item,dict) else [key])
        return result
    check(1145,scenarios(),"simulate",memory)
    def pathlen(t):
        values=paths(t)
        best=0
        for a,b in itertools.product(values,repeat=2):
            depth=0
            for x,y in zip(a,b):
                if x!=y:
                    break
                depth+=1
            seq=[values[a[:i]] for i in range(len(a),depth,-1)]+[values[b[:i]] for i in range(depth,len(b)+1)]
            if all(v==u+1 for u,v in zip(seq,seq[1:])):
                best=max(best,len(seq))
        return best
    check(1147,((t,) for t in trees(4,alphabet=(-1,0,1,2))),"longestConsecutive",pathlen)
    def data():
        for _ in range(256):
            yield (["root/d"+str(i)+" "+" ".join(f"k{j}.txt({rng.choice('abc')})" for j in range(rng.randint(1,4))) for i in range(rng.randint(1,6))],)
    def groups(paths):
        d={}
        for line in paths:
            folder,*items=line.split()
            for token in items:
                file,content=token[:-1].split("(")
                d.setdefault(content,[]).append(folder+"/"+file)
        return [a for a in d.values() if len(a)>1]
    check(1148,data(),"findDuplicate",groups)


def cases(check):
    ranks_1141_1146_1150(check)
    ranks_1142_1144_1149(check)
    ranks_1143_1145_1147_1148(check)
