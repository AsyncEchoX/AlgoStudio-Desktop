class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxCount(self, m: int, n: int, ops: list[list[int]]) -> int:  # @5
        k = len(ops)  # @6
        size = k + 2  # @7
        xs = [0] * (size)  # @8
        ys = [0] * (size)  # @9
        xs[k + 1] = m  # @10
        ys[k + 1] = n  # @11
        for i in range(0, k):  # @12
            xs[i + 1] = ops[i][0]  # @13
            ys[i + 1] = ops[i][1]  # @14
        xs.sort()  # @16
        ys.sort()  # @17
        diff = [[0] * (size) for _ in range(size)]  # @18
        for p in ops:  # @19
            x = 0  # @20
            y = 0  # @21
            while xs[x] < p[0]:  # @22
                x += 1  # @23
            while ys[y] < p[1]:  # @25
                y += 1  # @26
            diff[0][0] += 1  # @28
            diff[x][0] -= 1  # @29
            diff[0][y] -= 1  # @30
            diff[x][y] += 1  # @31
        best = -1  # @33
        area = 0  # @34
        for r in range(0, size - 1):  # @35
            for c in range(0, size - 1):  # @36
                if r > 0:  # @37
                    diff[r][c] += diff[r - 1][c]  # @38
                if c > 0:  # @40
                    diff[r][c] += diff[r][c - 1]  # @41
                if r > 0 and c > 0:  # @43
                    diff[r][c] -= diff[r - 1][c - 1]  # @44
                block = (xs[r + 1] - xs[r]) * (ys[c + 1] - ys[c])  # @46
                if block > 0:  # @47
                    value = diff[r][c]  # @48
                    if value > best:  # @49
                        best = value  # @50
                        area = 0  # @51
                    if value == best:  # @53
                        area += block  # @54
        return area  # @59
# %%
def solve(data, s):
    m=data.range(data.num(),1,40000)
    n=data.range(data.num(),1,40000)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=20 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,1,40000)
    data.check(all(r<=m and c<=n for r,c in a),"操作越界。")
    return s.maxCount(m,n,a)
