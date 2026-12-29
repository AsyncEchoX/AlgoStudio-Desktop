class Solution:  # @4 封装本题解法。
    def countTriplets(self,a):  # @5
        n = len(a)  # @6
        ans = 0  # @7
        freq = {}  # @8
        sums = {}  # @9
        freq[0] = 1  # @10
        x = 0  # @11
        for r in range(1,n+1):  # @12
            x ^= a[r-1]  # @13
            count = freq.get(x,0)  # @14
            offsets = sums.get(x,0)  # @15
            ans += count*(r-1)-offsets  # @16
            freq[x] = count+1  # @17
            sums[x] = offsets+r  # @18
        return ans  # @20
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数量应为 1 至 24 项。")
    for x in a:
        data.range(x,1,100000000)
    return s.countTriplets(a)
