class Solution:  # @4 封装解法，每次处理一组独立输入。
    def trulyMostPopular(self, labels: list[str], counts: list[int], pairs: list[list[int]]) -> list[str]:  # @5
        n = len(labels)  # @6
        rep = [0] * (n)  # @7
        for i in range(0, n):  # @8
            rep[i] = i  # @9
        for round in range(0, n):  # @11
            for p in pairs:  # @12
                low = min(rep[p[0]], rep[p[1]])  # @13
                rep[p[0]] = low  # @14
                rep[p[1]] = low  # @15
        sum = [0] * (n)  # @18
        for i in range(0, n):  # @19
            root = rep[i]  # @20
            sum[root] += counts[i]  # @21
        out = []  # @23
        for i in range(0, n):  # @24
            if sum[i] > 0:  # @25
                row = labels[i] + "(" + str(sum[i]) + ")"  # @26
                out.append(row)  # @27
        return out  # @30
# %%
def solve(data, s):
    a,w,t=data.words(),data.ints(),data.words()
    names=set(a)
    data.check(0<len(a)==len(w)==len(names) and len(t)%2==0 and len(t)<=32,"输入长度无效。")
    labels=sorted(names.union(t))
    data.check(len(labels)<=12,"名字过多。")
    for x in labels: data.check(re.fullmatch("[a-zA-Z]{1,12}",x),"名字无效。")
    counts,pairs=[0]*len(labels),[[0,0] for _ in range(len(t)//2)]
    for x,v in zip(a,w): counts[labels.index(x)]=data.range(v,1,10000000)
    for i,x in enumerate(t): pairs[i//2][i%2]=labels.index(x)
    return s.trulyMostPopular(labels,counts,pairs)
