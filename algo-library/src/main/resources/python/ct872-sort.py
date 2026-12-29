class Solution:  # @4 封装本题解法。
    def maxCoins(self,piles):  # @5
        n = len(piles)//3  # @6
        ans = 0  # @7
        piles.sort()  # @8
        for i in range(n,3*n,2):  # @9
            ans += piles[i]  # @10
        return ans  # @12
# %%
def solve(data,s):
    a=data.ints()
    data.check(3<=len(a)<=30,"数量应为 3 至 30 项。")
    for x in a:
        data.range(x,1,10000)
    data.check(len(a)%3==0,"长度须为三的倍数。")
    return s.maxCoins(a)
