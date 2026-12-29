class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxSumDivThree(self, nums: list[int]) -> int:  # @5
        first = [10000000, 10000000, 10000000]  # @6
        second = first.copy()  # @7
        total = 0  # @8
        for x in nums:  # @9
            total += x  # @10
            r = x % 3  # @11
            if x < first[r]:  # @12
                second[r] = first[r]  # @13
                first[r] = x  # @14
            else:  # @15
                if x < second[r]:  # @16
                    second[r] = x  # @17
        remain = total % 3  # @21
        if remain == 0:  # @22
            return total  # @23
        other = 3 - remain  # @25
        cost = min(first[remain], first[other] + second[other])  # @26
        return total - cost  # @27
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(1 <= item and item <= 10000, "nums 每个值应在 1 至 10000 之间。")
    return s.maxSumDivThree(nums)
