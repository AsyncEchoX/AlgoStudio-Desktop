class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def largestRectangleArea(self, heights: list[int]) -> int:  # @5
        best = 0  # @6
        for left in range(len(heights)):  # @7
            height = heights[left]  # @8
            for right in range(left, len(heights)):  # @9
                height = min(height, heights[right])  # @10
                area = height * (right - left + 1)  # @11
                best = max(best, area)  # @12
        return best  # @15
# %%
def solve(data, s):
    heights = data.ints()
    data.check(0 <= len(heights) and len(heights) <= 128, "heights 长度应在 0 到 128 之间。")
    for item in heights:
        data.check(0 <= item and item <= 10000, "heights 每个值应在 0 至 10000 之间。")
    return s.largestRectangleArea(heights)
