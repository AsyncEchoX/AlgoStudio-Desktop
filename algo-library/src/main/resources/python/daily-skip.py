class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def dailyTemperatures(self, temps: list[int]) -> list[int]:  # @5
        n = len(temps)  # @6
        ans = [0] * n  # @7
        for i in range(n - 2, -1, -1):  # @8
            j = i + 1  # @9
            while j < n and temps[j] <= temps[i]:  # @10
                if ans[j] == 0:  # @11
                    j = n  # @12
                    break  # @13
                j += ans[j]  # @15
            if j < n:  # @17
                ans[i] = j - i  # @18
        return ans  # @21
# %%
def solve(data, s):
    temps = data.ints()
    return s.dailyTemperatures(temps)
