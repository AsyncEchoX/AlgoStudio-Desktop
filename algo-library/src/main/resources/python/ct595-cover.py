class Solution:  # @4 封装本题解法。
    def findNthDigit(self, n: int) -> int:  # @5
        left, right = 0, n  # @6
        value, extra = 0, 0  # @7
        while left <= right:  # @8
            mid = left + (right - left) // 2  # @9
            count = 1  # @10
            p = 1  # @11
            while p <= mid:  # @12
                count += mid - p + 1  # @13
                p *= 10  # @14
            if count > n:  # @16
                value = mid  # @17
                extra = count - 1 - n  # @18
                right = mid - 1  # @19
            else:  # @20
                left = mid + 1  # @21
        while extra > 0:  # @24
            value //= 10  # @25
            extra -= 1  # @26
        return value % 10  # @28
# %%
def solve(data, s):
    return s.findNthDigit(data.range(data.num(),0,2147483647))
