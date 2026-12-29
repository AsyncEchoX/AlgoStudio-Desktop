class Solution:  # @4 封装本题解法。
    def numIdenticalPairs(self,a):  # @5
        ans = 0  # @6
        n = len(a)  # @7
        for i in range(n):  # @8
            for j in range(i+1,n):  # @9
                if a[i]==a[j]:  # @10
                    ans += 1  # @11
        return ans  # @15
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数量应为 1 至 24 项。")
    for x in a:
        data.range(x,1,100)
    return s.numIdenticalPairs(a)
