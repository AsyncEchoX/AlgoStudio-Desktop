class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findNthDigit(self, n: int) -> int:  # @5
        left = 1  # @6
        right = n  # @7
        while left < right:  # @8
            mid = left + (right - left) // 2  # @9
            total = self.digitsThrough(mid)  # @10
            if total < n:  # @11
                left = mid + 1  # @12
            else:  # @13
                right = mid  # @14
        total = self.digitsThrough(left)  # @17
        while total > n:  # @18
            left //= 10  # @19
            total -= 1  # @20
        return left % 10  # @22

    def digitsThrough(self, value: int) -> int:  # @25
        place = 1  # @26
        total = 0  # @27
        while place <= value:  # @28
            total += value - place + 1  # @29
            place *= 10  # @30
        return total  # @32
# %%
def solve(data, s):
    n = data.num()
    data.check(n > 0, "位置必须从 1 开始。")
    return s.findNthDigit(n)
