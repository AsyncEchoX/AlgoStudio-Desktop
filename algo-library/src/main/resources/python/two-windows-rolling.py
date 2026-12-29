class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxSumTwoNoOverlap(self, nums: list[int], firstLen: int, secondLen: int) -> int:  # @5
        ab = self.ordered(nums, firstLen, secondLen)  # @6
        ba = self.ordered(nums, secondLen, firstLen)  # @7
        return max(ab, ba)  # @8

    def ordered(self, nums: list[int], leftLen: int, rightLen: int) -> int:  # @11
        leftSum = 0  # @12
        rightSum = 0  # @13
        for j in range(leftLen):  # @14
            leftSum += nums[j]  # @15
        for j in range(leftLen, leftLen + rightLen):  # @17
            rightSum += nums[j]  # @18
        bestLeft = leftSum  # @20
        best = leftSum + rightSum  # @21
        for end in range(leftLen + rightLen, len(nums)):  # @22
            split = end - rightLen  # @23
            leftSum += nums[split] - nums[split - leftLen]  # @24
            bestLeft = max(bestLeft, leftSum)  # @25
            rightSum += nums[end] - nums[split]  # @26
            best = max(best, bestLeft + rightSum)  # @27
        return best  # @29
# %%
def solve(data, s):
    nums = data.ints()
    firstLen = data.num()
    secondLen = data.num()
    data.check(2 <= len(nums) and len(nums) <= 64, "nums 长度应在 2 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 100000, "nums 每个值应在 0 至 100000 之间。")
    data.check(firstLen > 0 and secondLen > 0 and firstLen <= len(nums) and secondLen <= len(nums) - firstLen, "两段必须非空且能同时放入数组。")
    return s.maxSumTwoNoOverlap(nums, firstLen, secondLen)
