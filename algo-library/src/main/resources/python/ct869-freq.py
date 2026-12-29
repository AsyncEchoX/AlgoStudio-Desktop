class Solution:  # @4 封装本题解法。
    def numIdenticalPairs(self,a):  # @5
        ans = 0  # @6
        count = [0]*101  # @7
        for x in a:  # @8
            old = count[x]  # @9
            ans += old  # @10
            count[x] += 1  # @11
        return ans  # @13
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数量应为 1 至 24 项。")
    for x in a:
        data.range(x,1,100)
    return s.numIdenticalPairs(a)
