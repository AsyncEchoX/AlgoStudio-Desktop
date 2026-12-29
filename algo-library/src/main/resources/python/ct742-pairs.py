class Solution:  # @4 封装本题解法。
    def maxProduct(self,a):  # @5
        best = 0  # @6
        for i in range(len(a)):  # @7
            for j in range(i+1,len(a)):  # @8
                value = (a[i]-1)*(a[j]-1)  # @9
                best = max(best,value)  # @10
        return best  # @13
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=40,"数量应为 2 至 40 项。")
    for x in a:
        data.range(x,1,1000)
    return s.maxProduct(a)
