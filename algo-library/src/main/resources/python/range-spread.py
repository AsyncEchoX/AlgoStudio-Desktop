class Solution:  # @4 把解法和辅助方法放在同一类中。
    def searchRange(self, a: list[int], target: int) -> list[int]:  # @5
        lo, hi = 0, len(a) - 1  # @6
        while lo <= hi:  # @7
            mid = lo + (hi - lo) // 2  # @8
            if a[mid] < target:  # @9
                lo = mid + 1  # @10
            elif a[mid] > target:  # @11
                hi = mid - 1  # @12
            else:  # @13
                left, right = mid, mid  # @14
                while left > 0 and a[left - 1] == target:  # @15
                    left -= 1  # @16
                while right + 1 < len(a) and a[right + 1] == target:  # @18
                    right += 1  # @19
                return [left, right]  # @21
        return [-1, -1]  # @24
# %%
def solve(data, s):
    a = data.ints()
    for i in range(1, len(a)):
        data.check(a[i - 1] <= a[i], '二分需要非递减数组')
    return s.searchRange(a, data.num())
