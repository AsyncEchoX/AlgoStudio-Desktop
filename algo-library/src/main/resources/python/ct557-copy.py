class Solution:  # @4 封装本题解法。
    def subSort(self, a):  # @5
        ordered = a.copy()  # @6
        ordered.sort()  # @7
        left = right = -1  # @8
        for i in range(len(a)):  # @9
            if a[i] != ordered[i]:  # @10
                if left == -1:  # @11
                    left = i  # @12
                right = i  # @14
        return [left, right]  # @17
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.subSort(nums)
