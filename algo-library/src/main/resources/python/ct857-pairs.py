class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minAvailableDuration(self, a: list[list[int]], b: list[list[int]], duration: int) -> list[int]:  # @5
        m = len(a)  # @6
        n = len(b)  # @7
        best = -1  # @8
        for i in range(0, m):  # @9
            for j in range(0, n):  # @10
                lo = max(a[i][0], b[j][0])  # @11
                hi = min(a[i][1], b[j][1])  # @12
                if hi - lo >= duration:  # @13
                    if best < 0 or lo < best:  # @14
                        best = lo  # @15
        if best >= 0:  # @20
            return [best, best + duration]  # @21
        return []  # @23
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=12 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,2147483647)
    b=data.grid()
    data.check(len(b)>=0 and len(b)<=12 and (len(b)==0 or len(b[0])==2),"数据尺寸无效。")
    for row in b:
        for x in row: data.range(x,0,2147483647)
    t=data.range(data.num(),1,2147483647)
    for i,(x,y) in enumerate(a):
        data.check(x<y and all(x>=v or u>=y for u,v in a[:i]),"区间长度不合法或重叠。")
    for i,(x,y) in enumerate(b):
        data.check(x<y and all(x>=v or u>=y for u,v in b[:i]),"区间长度不合法或重叠。")
    return s.minAvailableDuration(a,b,t)
