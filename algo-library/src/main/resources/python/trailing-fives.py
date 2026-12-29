class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def trailingZeroes(self, n: int) -> int:  # @5
        answer = 0  # @6
        while n >= 5:  # @7
            n = n // 5  # @8
            answer += n  # @9
        return answer  # @11
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 1000000000, "n 取值为 0 至 1000000000。")
    return s.trailingZeroes(n)
