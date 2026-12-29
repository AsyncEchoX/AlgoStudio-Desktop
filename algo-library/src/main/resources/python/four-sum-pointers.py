class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:  # @5
        nums.sort()  # @6
        n = len(nums)  # @7
        ans = []  # @8
        for i in range(n - 3):  # @9
            if i > 0 and nums[i] == nums[i - 1]:  # @10
                continue  # @11
            for j in range(i + 1, n - 2):  # @13
                if j > i + 1 and nums[j] == nums[j - 1]:  # @14
                    continue  # @15
                left = j + 1  # @17
                right = n - 1  # @18
                while left < right:  # @19
                    total = nums[i] + nums[j] + nums[left] + nums[right]  # @20
                    if total < target:  # @21
                        left += 1  # @22
                        continue  # @23
                    if total > target:  # @25
                        right -= 1  # @26
                        continue  # @27
                    ans.append([nums[i], nums[j], nums[left], nums[right]])  # @29
                    x = nums[left]  # @30
                    y = nums[right]  # @31
                    while left < right and nums[left] == x:  # @32
                        left += 1  # @33
                    while left < right and nums[right] == y:  # @35
                        right -= 1  # @36
        return ans  # @41
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(0 <= len(nums) and len(nums) <= 16, "nums 长度应在 0 到 16 之间。")
    for item in nums:
        data.check(-1000000000 <= item and item <= 1000000000, "nums 每个值应在 -1000000000 至 1000000000 之间。")
    data.check(-1000000000 <= target and target <= 1000000000, "target 取值为 -1000000000 至 1000000000。")
    return s.fourSum(nums, target)
