class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def grayCode(self, n: int) -> list[int]:  # @5
        result = []  # @6
        result.append(0)  # @7
        for bit in range(n):  # @8
            high = 1 << bit  # @9
            for i in range(len(result) - 1, -1, -1):  # @10
                value = result[i] | high  # @11
                result.append(value)  # @12
        return result  # @15
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 7, "n 取值为 1 至 7。")
    return s.grayCode(n)
