class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def dailyTemperatures(self, temps: list[int]) -> list[int]:  # @5
        ans = [0] * (len(temps))  # @6
        for i in range(len(temps)):  # @7
            for j in range(i + 1, len(temps)):  # @8
                if temps[j] > temps[i]:  # @9
                    ans[i] = j - i  # @10
                    break  # @11
        return ans  # @15
# %%
def solve(data, s):
    temps = data.ints()
    return s.dailyTemperatures(temps)
