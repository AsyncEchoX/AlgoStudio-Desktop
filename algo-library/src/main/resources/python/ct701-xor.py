class Solution:  # @4 封装本题解法。
    def swapNumbers(self,a):  # @5
        a[0] ^= a[1]  # @6
        a[1] ^= a[0]  # @7
        a[0] ^= a[1]  # @8
        return a  # @9
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)==2,"需要两个整数。")
    return s.swapNumbers(a)
