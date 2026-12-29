class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:  # @5
        nums.sort()  # @6
        n = len(nums)  # @7
        last = {}  # @8
        ans = []  # @9
        for i in range(n):  # @10
            last[nums[i]] = i  # @11
        for i in range(n - 3):  # @13
            if i > 0 and nums[i] == nums[i - 1]:  # @14
                continue  # @15
            for j in range(i + 1, n - 2):  # @17
                if j > i + 1 and nums[j] == nums[j - 1]:  # @18
                    continue  # @19
                for k in range(j + 1, n - 1):  # @21
                    if k > j + 1 and nums[k] == nums[k - 1]:  # @22
                        continue  # @23
                    need = target - nums[i] - nums[j] - nums[k]  # @25
                    if (-1000000000 <= need and need <= 1000000000) and last.get(need, -1) > k:  # @26
                        ans.append([nums[i], nums[j], nums[k], need])  # @27
        return ans  # @32
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(0 <= len(nums) and len(nums) <= 16, "nums 长度应在 0 到 16 之间。")
    for item in nums:
        data.check(-1000000000 <= item and item <= 1000000000, "nums 每个值应在 -1000000000 至 1000000000 之间。")
    data.check(-1000000000 <= target and target <= 1000000000, "target 取值为 -1000000000 至 1000000000。")
    return s.fourSum(nums, target)
