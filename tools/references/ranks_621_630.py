"""Independent checks for CodeTop ranks 621–630."""


def ranks_621_627_630(check):
    import random
    rng = random.Random(621)
    import itertools
    def patterns():
        for _ in range(90):
            n = rng.randint(1, 10)
            p = "".join(rng.choices("abc", k=n))
            yield p, ["dog" + c for c in p]
            yield p, rng.choices(["foo", "bar", "cat"], k=n + rng.randrange(2))
    check(621, patterns(), "wordPattern", lambda p, w: len(p) == len(w) and len(set(p)) == len(set(w)) == len(set(zip(p, w))))
    check(627, ((list(p),) for _ in range(4) for p in itertools.permutations([1, 2, 3])), "printInOrder", lambda p: "firstsecondthird")
    def paths():
        for _ in range(64):
            route = ["JFK"] + rng.choices(["JFK", "AAA", "BBB", "CCC"], k=rng.randint(1, 6))
            tickets = [[a, b] for a, b in zip(route, route[1:])]
            rng.shuffle(tickets)
            yield tickets,
    def plan(tickets):
        return min(["JFK"] + [b for a, b in p] for p in itertools.permutations(tickets)
                   if p[0][0] == "JFK" and all(a[1] == b[0] for a, b in zip(p, p[1:])))
    check(630, paths(), "findItinerary", plan)


def ranks_622_625_626(check):
    from .support import trees, paths, words
    from types import SimpleNamespace
    def nary(t):
        if t:
            return SimpleNamespace(val=t.val%3, children=[nary(x) for x in (t.left,t.right) if x])
    def flat(t):
        return [] if not t else [t]+[x for c in t.children for x in flat(c)]
    def label(t):
        return [(n.val,len(n.children)) for n in flat(t)]
    def verify(t,args):
        nodes=flat(t)
        ids={id(x) for x in nodes}
        assert len(ids)==len(nodes) and ids.isdisjoint(map(id,flat(args[0])))
        return label(t)
    many=SimpleNamespace(val=0,children=[nary(t) for t in trees(3,2)])
    check(622, [(x,) for x in [many,*map(nary,trees(6))]],"cloneTree",label,observe=verify)
    def levels(t):
        m=paths(t)
        return [[m[p] for p in sorted(m) if len(p)==i] for i in sorted(set(map(len,m)))]
    check(625, ((t,) for t in trees(6)),"levelOrder",levels)
    def rev(s):
        a=list(s)
        ids=[i for i,c in enumerate(s) if c.lower() in "aeiou"]
        for i,j in zip(ids,ids[::-1]):
            a[i]=s[j]
        return "".join(a)
    check(626, ((s,) for s in words("aIb!",5)), "reverseVowels", rev)


def ranks_623_624_628_629(check):
    from itertools import product, combinations
    from .support import arrays, words, subsets


    def seqs(a):
        seen = {}
        for n in range(2,len(a)+1):
            for choice in combinations(range(len(a)),n):
                s = tuple(a[i] for i in choice)
                if s == tuple(sorted(s)):
                    seen[s] = min(seen.get(s,1<<len(a)),sum(1<<i for i in choice))
        return [list(x) for x in sorted(seen,key=seen.get)]


    def superseq(a,b):
        def contains(w,s):
            stream = iter(w)
            return all(c in stream for c in s)
        return next(w for w in words("ab",len(a)+len(b),max(len(a),len(b))) if contains(w,a) and contains(w,b))

    check(623,arrays(stop=6,start=1),"findSubsequences",seqs)
    check(624,arrays(stop=7,start=1),"pivotIndex",
          lambda a:next((i for i in range(len(a)) if sum(a[:i])==sum(a[i+1:])), -1))
    check(628,product(words("ab",4,1),repeat=2),"shortestCommonSupersequence",superseq)
    check(629,arrays(stop=6,start=1),"findLHS",
          lambda a:max((len(s) for s in subsets(a) if s and max(s)-min(s)==1),default=0))


def cases(check):
    ranks_621_627_630(check)
    ranks_622_625_626(check)
    ranks_623_624_628_629(check)
