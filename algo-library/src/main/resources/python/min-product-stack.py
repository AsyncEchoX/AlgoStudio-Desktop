class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxMinProduct(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        prefix = [0] * (n + 1)  # @7
        for i in range(n):  # @8
            prefix[i + 1] = prefix[i] + nums[i]  # @9
        stack = []  # @11
        best = 0  # @12
        for right in range(n + 1):  # @13
            while len(stack) > 0 and (right == n or nums[stack[-1]] >= nums[right]):  # @14
                pos = stack[-1]  # @15
                stack.pop()  # @16
                left = 0 if len(stack) == 0 else stack[-1] + 1  # @17
                total = prefix[right] - prefix[left]  # @18
                best = max(best, total * nums[pos])  # @19
            if right < n:  # @21
                stack.append(right)  # @22
        return best  # @25
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 48, "nums 长度应在 1 到 48 之间。")
    for item in nums:
        data.check(0 <= item and item <= 100000000, "nums 每个值应在 0 至 100000000 之间。")
    return s.maxMinProduct(nums)
