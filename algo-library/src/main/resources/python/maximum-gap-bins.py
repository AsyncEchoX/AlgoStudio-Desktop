class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maximumGap(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        if n < 2:  # @7
            return 0  # @8
        low = nums[0]  # @10
        high = nums[0]  # @11
        for x in nums:  # @12
            low = min(low, x)  # @13
            high = max(high, x)  # @14
        if low == high:  # @16
            return 0  # @17
        width = (high - low + n - 2) // (n - 1)  # @19
        bottom = [0] * n  # @20
        top = [0] * n  # @21
        top[:] = [-1] * len(top)  # @22
        for x in nums:  # @23
            slot = (x - low) // width  # @24
            if top[slot] < 0:  # @25
                bottom[slot] = x  # @26
            bottom[slot] = min(bottom[slot], x)  # @28
            top[slot] = max(top[slot], x)  # @29
        last = low  # @31
        gap = 0  # @32
        for i in range(n):  # @33
            if top[i] >= 0:  # @34
                gap = max(gap, bottom[i] - last)  # @35
                last = top[i]  # @36
        return gap  # @39
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。")
    return s.maximumGap(nums)
