import math  # @- 使用标准库计算平方根。


class Solution:  # @4 封装本题解法。
    def bulbSwitch(self, n):  # @5
        r = int(math.sqrt(n))  # @6
        if r * r > n:  # @7
            r -= 1  # @8
        if (r + 1) * (r + 1) <= n:  # @10
            r += 1  # @11
        return r  # @13
# %%
def solve(data,s):
    return s.bulbSwitch(data.range(data.num(),0,1000000000))
