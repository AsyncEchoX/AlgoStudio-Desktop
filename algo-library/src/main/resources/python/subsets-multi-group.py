class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:  # @5
        nums.sort()  # @6
        result = []  # @7
        path = []  # @8
        self.collect(nums, len(nums), path, result)  # @9
        return result  # @10

    def collect(self, nums: list[int], end: int, path: list[int], result: list[list[int]]) -> None:  # @13
        if end == 0:  # @14
            subset = path.copy()  # @15
            subset.reverse()  # @16
            result.append(subset)  # @17
            return  # @18
        start = end - 1  # @20
        while start > 0 and nums[start - 1] == nums[end - 1]:  # @21
            start -= 1  # @22
        count = end - start  # @24
        self.collect(nums, start, path, result)  # @25
        for k in range(count):  # @26
            path.append(nums[start])  # @27
            self.collect(nums, start, path, result)  # @28
        for k in range(count):  # @30
            path.pop()  # @31
        return  # @33
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 8, "nums 长度应在 0 到 8 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.subsetsWithDup(nums)
