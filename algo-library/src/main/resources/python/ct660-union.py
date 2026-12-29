class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numIslands2(self, m: int, n: int, positions: list[list[int]]) -> list[int]:  # @5
        turns = len(positions)  # @6
        out = [0] * (turns)  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        parent = [0] * (m * n)  # @9
        parent = [-1] * (m*n)  # @10
        size = [0] * (m * n)  # @11
        count = 0  # @12
        for t in range(0, turns):  # @13
            r = positions[t][0]  # @14
            c = positions[t][1]  # @15
            id = r * n + c  # @16
            if parent[id] < 0:  # @17
                parent[id] = id  # @18
                size[id] = 1  # @19
                count += 1  # @20
                for d in range(0, 4):  # @21
                    u = r + delta[d]  # @22
                    v = c + delta[d + 1]  # @23
                    if u >= 0 and u < m and v >= 0 and v < n:  # @24
                        other = u * n + v  # @25
                        if parent[other] >= 0:  # @26
                            a = id  # @27
                            while parent[a] != a:  # @28
                                parent[a] = parent[parent[a]]  # @29
                                a = parent[a]  # @30
                            b = other  # @32
                            while parent[b] != b:  # @33
                                parent[b] = parent[parent[b]]  # @34
                                b = parent[b]  # @35
                            if a != b:  # @37
                                if size[a] < size[b]:  # @38
                                    tmp = a  # @39
                                    a = b  # @40
                                    b = tmp  # @41
                                parent[b] = a  # @43
                                size[a] += size[b]  # @44
                                count -= 1  # @45
            out[t] = count  # @51
        return out  # @53
# %%
def solve(data, s):
    m,n=data.range(data.num(),1,5),data.range(data.num(),1,5)
    a=data.grid()
    data.check(1<=len(a)<=12 and len(a[0])==2,"需要坐标对。")
    for r,c in a:
        data.range(r,0,m-1)
        data.range(c,0,n-1)
    return s.numIslands2(m,n,a)
