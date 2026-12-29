class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxCount(self, m: int, n: int, ops: list[list[int]]) -> int:  # @5
        k = len(ops)  # @6
        rows = m  # @7
        cols = n  # @8
        for p in ops:  # @9
            rows = min(rows, p[0])  # @10
            cols = min(cols, p[1])  # @11
        return rows * cols  # @13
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
