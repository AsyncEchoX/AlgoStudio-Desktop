class Solution:  # @4 封装本题解法。
    def minMoves(self,a):  # @5
        total = 0  # @6
        a.sort()  # @7
        n = len(a)  # @8
        for i in range(n-1,0,-1):  # @9
            gap = a[i]-a[i-1]  # @10
            total += gap*(n-i)  # @11
        return total  # @13
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,-1000000,1000000)
    return s.minMoves(a)
