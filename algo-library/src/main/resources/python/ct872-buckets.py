class Solution:  # @4 封装本题解法。
    def maxCoins(self,piles):  # @5
        n = len(piles)//3  # @6
        ans = 0  # @7
        freq = {}  # @8
        for v in piles:  # @9
            freq[v] = freq.get(v,0)+1  # @10
        seen = 0  # @12
        for v in sorted(freq,reverse=True):  # @13
            take = min(freq[v],2*n-seen)  # @14
            mine = (seen+take)//2-seen//2  # @15
            ans += mine*v  # @16
            seen += take  # @17
        return ans  # @19
# %%
def solve(data,s):
    a=data.ints()
    data.check(3<=len(a)<=30,"数量应为 3 至 30 项。")
    for x in a:
        data.range(x,1,10000)
    data.check(len(a)%3==0,"长度须为三的倍数。")
    return s.maxCoins(a)
