class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numWays(self, n: int) -> int:  # @5
        a = 1  # @6
        b = 1  # @7
        if n == 0:  # @8
            return a  # @9
        for i in range(n):  # @11
            following = (a + b) % 1000000007  # @12
            a = b  # @13
            b = following  # @14
        return a  # @16
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 100, "n 取值为 0 至 100。")
    return s.numWays(n)
