class Solution:  # @4 封装本题解法。
    def swapNumbers(self,a):  # @5
        if (a[0] < 0) == (a[1] < 0):  # @6
            a[0] -= a[1]  # @7
            a[1] += a[0]  # @8
            a[0] = a[1]-a[0]  # @9
        else:  # @10
            a[0] += a[1]  # @11
            a[1] = a[0]-a[1]  # @12
            a[0] -= a[1]  # @13
        return a  # @15
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)==2,"需要两个整数。")
    return s.swapNumbers(a)
