class Solution:  # @4 封装本题解法。
    def countTriplets(self,a):  # @5
        n = len(a)  # @6
        ans = 0  # @7
        for i in range(n-1):  # @8
            x = a[i]  # @9
            for k in range(i+1,n):  # @10
                x ^= a[k]  # @11
                if x==0:  # @12
                    ans += k-i  # @13
        return ans  # @17
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数量应为 1 至 24 项。")
    for x in a:
        data.range(x,1,100000000)
    return s.countTriplets(a)
