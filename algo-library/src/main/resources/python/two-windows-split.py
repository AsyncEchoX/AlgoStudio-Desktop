class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxSumTwoNoOverlap(self, nums: list[int], firstLen: int, secondLen: int) -> int:  # @5
        n = len(nums)  # @6
        prefix = [0] * (n + 1)  # @7
        for i in range(n):  # @8
            prefix[i + 1] = prefix[i] + nums[i]  # @9
        bestRight = [0] * (n + 1)  # @11
        for i in range(n - firstLen, -1, -1):  # @12
            window = prefix[i + firstLen] - prefix[i]  # @13
            bestRight[i] = max(bestRight[i + 1], window)  # @14
        bestLeft = 0  # @16
        ans = 0  # @17
        for start in range(n - secondLen + 1):  # @18
            end = start + secondLen  # @19
            current = prefix[end] - prefix[start]  # @20
            if start >= firstLen:  # @21
                bestLeft = max(bestLeft, prefix[start] - prefix[start - firstLen])  # @22
                ans = max(ans, current + bestLeft)  # @23
            if end + firstLen <= n:  # @25
                ans = max(ans, current + bestRight[end])  # @26
        return ans  # @29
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
