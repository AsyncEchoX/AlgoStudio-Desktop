class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxArea(self, h: list[int]) -> int:  # @5 每轮只移动较矮的一侧，面积按两端中较小的高度计算。
        l, r = 0, len(h) - 1  # @6
        best = 0  # @7
        while l < r:  # @8
            height = min(h[l], h[r])  # @9
            area = (r - l) * height  # @10
            best = max(best, area)  # @11
            if h[l] <= h[r]:  # @12
                l += 1  # @- 更新 l，供下一步使用。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                r -= 1  # @- 更新 r，供下一步使用。
        return best  # @14
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x >= 0, '高度不能为负')
    return s.maxArea(a)
