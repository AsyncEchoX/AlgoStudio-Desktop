class Solution:  # @4 封装本题解法。
    def twoSumLessThanK(self, a, k):  # @5
        best = -1  # @6
        a.sort()  # @7
        i, j = 0, len(a) - 1  # @8
        while i < j:  # @9
            sum = a[i] + a[j]  # @10
            if sum < k:  # @11
                best = max(best, sum)  # @12
                i += 1  # @13
            else:  # @14
                j -= 1  # @15
        return best  # @18
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)<=40,"至多 40 项。")
    for x in a:
        data.range(x,1,1000)
    return s.twoSumLessThanK(a,data.range(data.num(),1,2000))
