class Solution:  # @4 把解法和辅助方法放在同一类中。
    def search(self, a: list[int], target: int) -> int:  # @5
        lo, hi, answer = 0, len(a) - 1, -1  # @6
        while lo <= hi:  # @7
            mid = lo + (hi - lo) // 2  # @8
            if a[mid] < target:  # @9
                lo = mid + 1  # @10
            else:  # @11
                if a[mid] == target:  # @12
                    answer = mid  # @13
                hi = mid - 1  # @15
        return answer  # @18
# %%
def solve(data, s):
    a = data.ints()
    for i in range(1, len(a)):
        data.check(a[i - 1] <= a[i], '二分查找要求数组按非递减顺序排列。')
    return s.search(a, data.num())
