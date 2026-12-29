class Solution:  # @4 封装本题解法。
    def hIndex(self,a):  # @5
        n = len(a)  # @6
        step = 1  # @7
        while step <= n//2:  # @8
            step *= 2  # @9
        h = 0  # @11
        while step > 0:  # @12
            candidate = h+step  # @13
            if candidate <= n and a[n-candidate] >= candidate:  # @14
                h = candidate  # @15
            step //= 2  # @17
        return h  # @19
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=60,"需要 1 至 60 项。")
    data.check(a==sorted(a) and 0<=a[0] and a[-1]<=1000,"引用数须在 0 至 1000 之间且非递减。")
    return s.hIndex(a)
