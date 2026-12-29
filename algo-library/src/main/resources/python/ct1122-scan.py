class Solution:  # @4 封装本题解法。
    def finalPrices(self,prices):  # @5
        out=prices.copy()  # @6
        n=len(prices)  # @7
        for i in range(n):  # @8
            for j in range(i+1,n):  # @9
                if prices[j]<=prices[i]:  # @10
                    out[i]-=prices[j]  # @11
                    break  # @12
        return out  # @16
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1,1000)
    return s.finalPrices(a)
