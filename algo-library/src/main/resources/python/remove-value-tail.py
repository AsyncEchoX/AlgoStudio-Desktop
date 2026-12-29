class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeElement(self, nums: list[int], val: int) -> int:  # @5
        left = 0  # @6
        end = len(nums)  # @7
        while left < end:  # @8
            if nums[left] == val:  # @9
                end -= 1  # @10
                nums[left] = nums[end]  # @11
            else:  # @12
                left += 1  # @13
        return end  # @16
# %%
def solve(data, s):
    nums = data.ints()
    val = data.num()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-100000 <= item and item <= 100000, "nums 每个值应在 -100000 至 100000 之间。")
    data.check(-100000 <= val and val <= 100000, "val 取值为 -100000 至 100000。")
    size=s.removeElement(nums, val)
    return nums[:size]
