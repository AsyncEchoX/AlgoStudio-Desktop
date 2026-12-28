class Solution:  # @4 把解法和辅助方法放在同一类中。
    def trap(self, h: list[int]) -> int:  # @5
        n = len(h)  # @6
        left = [0] * n  # @7
        right = [0] * n  # @8
        water = 0  # @9
        for i in range(n):  # @10
            left[i] = h[i] if i == 0 else max(left[i - 1], h[i])  # @11
        for i in range(n - 1, -1, -1):  # @13
            right[i] = h[i] if i == n - 1 else max(right[i + 1], h[i])  # @14
        for i in range(n):  # @16
            depth = min(left[i], right[i]) - h[i]  # @17
            water += depth  # @18
        return water  # @20
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x >= 0, '高度不能为负')
    return s.trap(a)
