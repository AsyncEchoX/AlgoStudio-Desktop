class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lenLongestFibSubseq(self, nums: list[int]) -> int:  # @5
        values = set()  # @6
        for x in nums:  # @7
            values.add(x)  # @8
        best = 0  # @10
        for i in range(len(nums)):  # @11
            for j in range(i + 1, len(nums)):  # @12
                a = nums[i]  # @13
                b = nums[j]  # @14
                if b - a < a and b - a in values:  # @15
                    continue  # @16
                length = 2  # @18
                while a + b in values:  # @19
                    nextValue = a + b  # @20
                    a = b  # @21
                    b = nextValue  # @22
                    length += 1  # @23
                if length > 2:  # @25
                    best = max(best, length)  # @26
        return best  # @30
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 20, "nums 长度应在 0 到 20 之间。")
    for item in nums:
        data.check(1 <= item and item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] < nums[z], "输入需要严格递增。")
    return s.lenLongestFibSubseq(nums)
