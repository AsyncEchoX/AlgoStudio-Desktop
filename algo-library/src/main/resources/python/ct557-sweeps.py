class Solution:  # @4 封装本题解法。
    def subSort(self, a):  # @5
        high, low = -2**31, 2**31 - 1  # @6
        left = right = -1  # @7
        for i in range(len(a)):  # @8
            j = len(a) - 1 - i  # @9
            if a[i] < high:  # @10
                right = i  # @11
            if a[j] > low:  # @13
                left = j  # @14
            high = max(high, a[i])  # @16
            low = min(low, a[j])  # @17
        return [left, right]  # @19
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.subSort(nums)
