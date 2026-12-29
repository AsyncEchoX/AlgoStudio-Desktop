class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canReach(self, a: list[int], start: int) -> bool:  # @5
        n = len(a)  # @6
        good = [0] * (n)  # @7
        for i in range(0, n):  # @8
            if a[i] == 0:  # @9
                good[i] = 1  # @10
        for round in range(1, n):  # @13
            changed = False  # @14
            for i in range(0, n):  # @15
                l = i - a[i]  # @16
                r = i + a[i]  # @17
                if good[i] == 0 and ((l >= 0 and good[l] == 1) or (r < n and good[r] == 1)):  # @18
                    good[i] = 1  # @19
                    changed = True  # @20
            if not changed:  # @23
                break  # @24
        return good[start] == 1  # @27
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=40,"数据尺寸无效。")
    for x in a: data.range(x,0,39)
    start=data.range(data.num(),0,39)
    data.check(start<len(a) and max(a)<len(a),"起点或步长越界。")
    return s.canReach(a,start)
