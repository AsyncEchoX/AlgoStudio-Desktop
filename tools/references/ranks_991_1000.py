"""Independent checks for CodeTop ranks 991–1000."""


def ranks_991_993_994(check):
    import random
    rng = random.Random(991)
    def four(nums):
        total = 0
        for x in nums:
            factors = [d for d in range(1, x + 1) if x % d == 0]
            if len(factors) == 4:
                total += sum(factors)
        return total
    check(991, [([1, 8, 27, 49, 100000, 99991],)] + [([rng.randint(1, 500) for _ in range(12)],) for _ in range(80)], "sumFourDivisors", four)
    def soccer(ids, names, matches):
        outcomes = {i: [] for i in ids}
        for a, b, x, y in matches:
            outcomes[a].append((x > y) - (x < y))
            outcomes[b].append((y > x) - (y < x))
        table = [(3 * outcomes[t].count(1) + outcomes[t].count(0), t, name) for t, name in zip(ids, names)]
        return [f"{t} {name} {p}" for p, t, name in sorted(table, key=lambda z: (-z[0], z[1]))]
    teams = [([1], ["A"], []), ([2147483647,-2147483648],["Sun","Moon"],[[2147483647,-2147483648,0,0]])]
    for _ in range(90):
        ids = rng.sample(range(-20, 30), rng.randint(2, 10))
        teams.append((ids, list("ABCDEFGHIJ"[:len(ids)]), [rng.sample(ids, 2)+[rng.randrange(4),rng.randrange(4)] for _ in range(rng.randrange(30))]))
    check(993, teams, "teamScores", soccer)
    def life(board):
        from collections import Counter
        alive = {(i,j) for i,row in enumerate(board) for j,x in enumerate(row) if x}
        count = Counter((i+x,j+y) for i,j in alive for x in (-1,0,1) for y in (-1,0,1) if x or y)
        survivors = {p for p,c in count.items() if c == 3 or c == 2 and p in alive}
        return [[int((i,j) in survivors) for j in range(len(row))] for i,row in enumerate(board)]
    check(994, [([[(bits >> (3*i+j)) & 1 for j in range(3)] for i in range(3)],) for bits in range(512)] + [([[rng.randrange(2) for _ in range(n)] for _ in range(m)],) for n in range(1,7) for m in range(1,7)], "gameOfLife", life)


def ranks_992_995_996_999(check):
    from .support import matrices
    from itertools import combinations,product
    from math import prod
    def coin(p,k):
        return sum(prod(v if i in chosen else 1-v for i,v in enumerate(p)) for chosen in combinations(range(len(p)),k))
    check(992,((list(p),k) for n in range(1,5) for p in product((0.0,0.1,0.5,1.0),repeat=n) for k in range(n+1)), "probabilityOfHeads",coin,equivalent=lambda a,b:abs(a-b)<=1e-9)
    def routes(m,n):
        for downs in combinations(range(m+n-2),m-1):
            r=c=0
            path=[(r,c)]
            for i in range(m+n-2):
                if i in downs:r+=1
                else:c+=1
                path.append((r,c))
            yield path
    def cherry(a):
        valid=[set(p) for p in routes(len(a),len(a)) if all(a[i][j]>=0 for i,j in p)]
        return max((sum(a[i][j] for i,j in l|r) for l in valid for r in valid),default=0)
    check(995,((a,) for a, in matrices(((1,1),(2,2),(3,3)),(-1,0,1)) if a[0][0]>=0 and a[-1][-1]>=0 and (len(a)<3 or a[0][0]==a[-1][-1]==1 and a[1][1]!=-1)),"cherryPickup",cherry)
    def color(n,k):
        return sum(all(not (x==y==z) for x,y,z in zip(a,a[1:],a[2:])) for a in product(range(k),repeat=n))
    check(996,product(range(1,8),range(1,5)),"numWays",color)
    def dungeon(a):
        def require(path):
            s=low=0
            for i,j in path:
                s+=a[i][j]
                low=min(low,s)
            return 1-low
        return min(require(p) for p in routes(len(a),len(a[0])))
    check(999,matrices(((1,1),(2,2),(2,3),(3,2)),(-3,1,2)),"calculateMinimumHP",dungeon)


def ranks_997_998_1000(check):
    import itertools as it
    from .support import arrays,words
    def pal(s):
        return sorted({"".join(t) for t in it.permutations(s) if t==t[::-1]})
    check(997,((s,) for s in words("abc",5,1)),"generatePalindromes",pal,normalize=sorted)
    def angle(h,m):
        pos=(h*60+m)%720
        target=m*12
        return min((pos-target)%720,(target-pos)%720)/2
    check(998,it.product(range(1,13),range(60)),"angleClock",angle)
    def inputs():
        for a, in arrays((0,1,2),4,1):
            vals=sorted(set(a))
            for k in range(1,len(vals)+1):
                for b in it.permutations(vals,k):
                    yield a,list(b)
    def order(a,b):
        return [y for x in b for y in a if y==x]+sorted(x for x in a if x not in b)
    check(1000,inputs(),"relativeSortArray",order)


def cases(check):
    ranks_991_993_994(check)
    ranks_992_995_996_999(check)
    ranks_997_998_1000(check)
