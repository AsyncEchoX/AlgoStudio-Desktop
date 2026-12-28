class Solution:  # @4 把解法和辅助方法放在同一类中。
    def trap(self, h: list[int]) -> int:  # @5
        l, r = 0, len(h) - 1  # @6
        leftMax, rightMax = 0, 0  # @7
        water = 0  # @8
        while l <= r:  # @9
            leftMax = max(leftMax, h[l])  # @10
            rightMax = max(rightMax, h[r])  # @11
            if leftMax <= rightMax:  # @12
                water += leftMax - h[l]  # @13
                l += 1  # @- 更新 l，供下一步使用。
            else:  # @14
                water += rightMax - h[r]  # @15
                r -= 1  # @- 更新 r，供下一步使用。
        return water  # @18
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x >= 0, '高度不能为负')
    return s.trap(a)
