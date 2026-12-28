class Solution:  # @4 把解法和辅助方法放在同一类中。
    def search(self, a: list[int], target: int) -> int:  # @5
        n, lo = len(a), 0  # @6
        hi = n - 1  # @- 把右侧计算结果保存到 hi。
        if n == 0:  # @7
            return -1  # @8
        while lo < hi:  # @10
            mid = lo + (hi - lo) // 2  # @11
            if a[mid] > a[hi]:  # @12
                lo = mid + 1  # @- 把右侧计算结果保存到 lo。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                hi = mid  # @13
        pivot = lo  # @15
        lo = 0  # @16
        hi = n - 1  # @17
        while lo <= hi:  # @18
            mid = lo + (hi - lo) // 2  # @19
            pos = (pivot + mid) % n  # @20
            if a[pos] == target:  # @21
                return pos  # @22
            if a[pos] < target:  # @24
                lo = mid + 1  # @- 把右侧计算结果保存到 lo。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                hi = mid - 1  # @25
        return -1  # @27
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
