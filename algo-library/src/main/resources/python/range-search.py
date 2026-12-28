class Solution:  # @4 把解法和辅助方法放在同一类中。
    def searchRange(self, a: list[int], target: int) -> list[int]:  # @5
        first = self.bound(a, target, False)  # @6
        after = self.bound(a, target, True)  # @7
        return [-1, -1] if first == after else [first, after - 1]  # @8

    def bound(self, a: list[int], target: int, upper: bool) -> int:  # @11
        left, right = 0, len(a)  # @12
        while left < right:  # @13
            mid = left + (right - left) // 2  # @14
            skip = a[mid] < target or (upper and a[mid] == target)  # @15
            if skip:  # @16
                left = mid + 1  # @- 排除中点与左段，从中点后一格继续。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                right = mid  # @- 把右边界收至中点，保留左段。
        return left  # @18
# %%
def solve(data, s):
    a = data.ints()
    for i in range(1, len(a)):
        data.check(a[i - 1] <= a[i], '二分需要非递减数组')
    return s.searchRange(a, data.num())
