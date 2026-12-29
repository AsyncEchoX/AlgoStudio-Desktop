class Solution:  # @4 封装本题解法。
    def minMoves(self,a):  # @5
        total = 0  # @6
        low = a[0]  # @7
        for x in a:  # @8
            low = min(low,x)  # @9
        for x in a:  # @11
            total += x-low  # @12
        return total  # @14
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,-1000000,1000000)
    return s.minMoves(a)
