class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def grayCode(self, n: int) -> list[int]:  # @5
        result = []  # @6
        size = 1 << n  # @7
        for i in range(size):  # @8
            value = i ^ (i >> 1)  # @9
            result.append(value)  # @10
        return result  # @12
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 7, "n 取值为 1 至 7。")
    return s.grayCode(n)
