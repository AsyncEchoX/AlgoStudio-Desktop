class Solution:  # @4 封装解法，每次处理一组独立输入。
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:  # @5
        m = len(connections)  # @6
        if m < n - 1:  # @7
            return -1  # @8
        parent = [0] * (n)  # @10
        size = [0] * (n)  # @11
        groups = n  # @12
        for i in range(0, n):  # @13
            parent[i] = i  # @14
            size[i] = 1  # @15
        for p in connections:  # @17
            a = p[0]  # @18
            while parent[a] != a:  # @19
                a = parent[a]  # @20
            b = p[1]  # @22
            while parent[b] != b:  # @23
                b = parent[b]  # @24
            if a != b:  # @26
                if size[a] > size[b]:  # @27
                    tmp = a  # @28
                    a = b  # @29
                    b = tmp  # @30
                parent[a] = b  # @32
                size[b] += size[a]  # @33
                groups -= 1  # @34
        return groups - 1  # @37
# %%
def solve(data, s):
    n=data.range(data.num(),1,12)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=32 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,n-1)
    seen=set()
    for u,v in a:
        x,y=sorted((u,v))
        data.check(x<y and (x,y) not in seen,"不能有自环或重复连接。")
        seen.add((x,y))
    return s.makeConnected(n,a)
