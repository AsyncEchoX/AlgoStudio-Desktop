class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minOperations(self, n: int) -> int:  # @5
        k = n // 2  # @6
        other = n - k  # @7
        ans = k * other  # @8
        return ans  # @9
# %%
def solve(data, s):
    n=data.range(data.num(),1,10000)
    return s.minOperations(n)
