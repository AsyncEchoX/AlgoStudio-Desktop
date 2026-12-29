class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numTrees(self, n: int) -> int:  # @5
        count = 1  # @6
        for i in range(n):  # @7
            count = count * (4 * i + 2) // (i + 2)  # @8
        return count  # @10
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 19, "n 取值为 0 至 19。")
    return s.numTrees(n)
