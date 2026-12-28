class Solution:  # @4 把解法和辅助方法放在同一类中。
    def firstMissingPositive(self, a: list[int]) -> int:  # @5
        n = len(a)  # @6
        for i in range(n):  # @7
            while a[i] >= 1 and a[i] <= n and a[a[i] - 1] != a[i]:  # @8
                x = a[i]  # @9
                dest = x - 1  # @- 把右侧计算结果保存到 dest。
                a[i] = a[dest]  # @10
                a[dest] = x  # @11
        for i in range(n):  # @14
            if a[i] != i + 1:  # @15
                return i + 1  # @16
        return n + 1  # @19
# %%
def solve(data, s):
    return s.firstMissingPositive(data.ints())
