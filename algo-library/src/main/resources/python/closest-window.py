class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findClosestElements(self, nums: list[int], k: int, x: int) -> list[int]:  # @5
        left = 0  # @6
        right = len(nums) - k  # @7
        while left < right:  # @8
            mid = (left + right) // 2  # @9
            if x - nums[mid] > nums[mid + k] - x:  # @10
                left = mid + 1  # @11
            else:  # @12
                right = mid  # @13
        answer = []  # @16
        for i in range(left, left + k):  # @17
            answer.append(nums[i])  # @18
        return answer  # @20
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    x = data.num()
    data.check(1 <= len(nums) and len(nums) <= 80, "nums 长度应在 1 到 80 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] <= nums[z], "输入需要非递减。")
    data.check(1 <= k and k <= len(nums), "k 需要位于 1 和数组长度之间。")
    data.check(-1000000 <= x and x <= 1000000, "x 取值为 -1000000 至 1000000。")
    return s.findClosestElements(nums, k, x)
