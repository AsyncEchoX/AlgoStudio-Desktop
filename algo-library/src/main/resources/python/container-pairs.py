class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxArea(self, height: list[int]) -> int:  # @5
        best = 0  # @6
        for left in range(len(height)):  # @7
            for right in range(left + 1, len(height)):  # @8
                level = min(height[left], height[right])  # @9
                area = level * (right - left)  # @10
                best = max(best, area)  # @11
        return best  # @14
# %%
def solve(data, s):
    height = data.ints()
    data.check(0 <= len(height) and len(height) <= 128, "height 长度应在 0 到 128 之间。")
    for item in height:
        data.check(0 <= item and item <= 2147483647, "height 每个值应在 0 至 2147483647 之间。")
    return s.maxArea(height)
