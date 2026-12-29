class Solution:  # @4 封装本题解法。
    def largestSumAfterKNegations(self,a,k):  # @5
        total = 0  # @6
        a.sort()  # @7
        low = abs(a[0])  # @8
        for x in a:  # @9
            low = min(low,abs(x))  # @10
            if k>0 and x<0:  # @11
                x = -x  # @12
                k -= 1  # @13
            total += x  # @15
        if k%2==1:  # @17
            total -= 2*low  # @18
        return total  # @20
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数量应为 1 至 24 项。")
    for x in a:
        data.range(x,-100,100)
    return s.largestSumAfterKNegations(a,data.range(data.num(),1,30))
