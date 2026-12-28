class Solution:  # @4 把解法和辅助方法放在同一类中。
    def search(self, a: list[int], target: int) -> int:  # @5
        left, right = 0, len(a)  # @6
        while left < right:  # @7
            mid = left + (right - left) // 2  # @8
            if a[mid] == target:  # @9
                return mid  # @10
            if a[left] <= a[mid]:  # @13
                keepLeft = a[left] <= target and target < a[mid]  # @14
            else:  # @15
                keepLeft = not (a[mid] < target and target <= a[right - 1])  # @16
            if keepLeft:  # @18
                right = mid  # @- 把右边界收至中点，保留左段。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                left = mid + 1  # @- 排除中点与左段，从中点后一格继续。
        return -1  # @20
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
    return s.search(a, data.num())
