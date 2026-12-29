class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canThreePartsEqualSum(self, nums: list[int]) -> bool:  # @5
        total = 0  # @6
        for value in nums:  # @7
            total += value  # @8
        if len(nums) < 3 or total % 3 != 0:  # @10
            return False  # @11
        target = total // 3  # @13
        parts = 0  # @14
        current = 0  # @15
        for i in range(len(nums) - 1):  # @16
            current += nums[i]  # @17
            if current == target:  # @18
                parts += 1  # @19
                current = 0  # @20
                if parts == 2:  # @21
                    return True  # @22
        return False  # @26
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 60, "nums 长度应在 0 到 60 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.canThreePartsEqualSum(nums)
