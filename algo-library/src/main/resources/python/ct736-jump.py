class Solution:  # @4 封装本题解法。
    def spans(self,prices):  # @5
        n = len(prices)  # @6
        out = [0]*n  # @7
        for i in range(n):  # @8
            j = i-1  # @9
            while j>=0 and prices[j]<=prices[i]:  # @10
                j -= out[j]  # @11
            out[i] = i-j  # @13
        return out  # @15
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1,100000)
    return s.spans(a)
