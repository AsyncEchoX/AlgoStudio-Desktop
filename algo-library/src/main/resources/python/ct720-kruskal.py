class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minimumCost(self, n: int, connections: list[list[int]]) -> int:  # @5
        cost = 0  # @6
        parent = [0] * (n + 1)  # @7
        size = [0] * (n + 1)  # @8
        for i in range(1, n + 1):  # @9
            parent[i] = i  # @10
            size[i] = 1  # @11
        parts = n  # @13
        connections.sort(key=lambda e:e[2])  # @14
        for e in connections:  # @15
            a = e[0]  # @16
            while parent[a] != a:  # @17
                parent[a] = parent[parent[a]]  # @18
                a = parent[a]  # @19
            b = e[1]  # @21
            while parent[b] != b:  # @22
                parent[b] = parent[parent[b]]  # @23
                b = parent[b]  # @24
            if a != b:  # @26
                if size[a] < size[b]:  # @27
                    temp = a  # @28
                    a = b  # @29
                    b = temp  # @30
                parent[b] = a  # @32
                size[a] += size[b]  # @33
                cost += e[2]  # @34
                parts -= 1  # @35
        if parts > 1:  # @38
            return -1  # @39
        return cost  # @41
# %%
def solve(data, s):
    n=data.range(data.num(),1,7)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=16 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,100000)
    for u,v,w in a: data.check(1<=u<=n and 1<=v<=n and u!=v,"道路端点无效。")
    return s.minimumCost(n,a)
