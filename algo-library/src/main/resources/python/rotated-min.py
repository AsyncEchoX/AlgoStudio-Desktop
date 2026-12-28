class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findMin(self, a: list[int]) -> int:  # @5
        left, right = 0, len(a)  # @6
        end = a[len(a) - 1]  # @7
        while left < right:  # @8
            mid = left + (right - left) // 2  # @9
            if a[mid] > end:  # @10
                left = mid + 1  # @- 排除中点与左段，从中点后一格继续。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                right = mid  # @- 把右边界收至中点，保留左段。
        return a[left]  # @12
# %%
def solve(data, s):
    a = data.ints()
    drops = 0
    for i in range(len(a)):
        next = a[(i + 1) % len(a)]
        if a[i] > next:
            drops += 1
        data.check(len(a) <= 1 or a[i] != next, '旋转数组要求互异元素')
    data.check(drops <= 1, '请提供严格递增数组的一次旋转')
    data.check(len(a) > 0, '最小值要求至少一个元素')
    return s.findMin(a)
