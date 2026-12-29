class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minOperations(self, n: int) -> int:  # @5
        half = n // 2  # @6
        ans = 0  # @7
        for i in range(0, half):  # @8
            value = 2 * i + 1  # @9
            gap = n - value  # @10
            ans += gap  # @11
        return ans  # @13
# %%
def solve(data, s):
    n=data.range(data.num(),1,10000)
    return s.minOperations(n)
