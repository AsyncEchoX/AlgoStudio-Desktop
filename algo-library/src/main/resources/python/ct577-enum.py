class Solution:  # @4 封装本题解法。
    def twoSumLessThanK(self, a, k):  # @5
        best = -1  # @6
        n = len(a)  # @7
        for i in range(n):  # @8
            for j in range(i + 1, n):  # @9
                sum = a[i] + a[j]  # @10
                if best < sum < k:  # @11
                    best = sum  # @12
        return best  # @16
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)<=40,"至多 40 项。")
    for x in a:
        data.range(x,1,1000)
    return s.twoSumLessThanK(a,data.range(data.num(),1,2000))
