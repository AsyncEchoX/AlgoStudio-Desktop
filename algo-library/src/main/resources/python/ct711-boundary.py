class Solution:  # @4 封装本题解法。
    def hIndex(self,a):  # @5
        n = len(a)  # @6
        l, r = 0, n  # @7
        while l < r:  # @8
            m = (l+r)//2  # @9
            if a[m] >= n-m:  # @10
                r = m  # @11
            else:  # @12
                l = m+1  # @13
        return n-l  # @16
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=60,"需要 1 至 60 项。")
    data.check(a==sorted(a) and 0<=a[0] and a[-1]<=1000,"引用数须在 0 至 1000 之间且非递减。")
    return s.hIndex(a)
