class Solution:  # @4 封装解法，每次处理一组独立输入。
    def containsDuplicate(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        seen = set()  # @7
        for i in range(0, n):  # @8
            if nums[i] in seen:  # @9
                return True  # @10
            seen.add(nums[i])  # @12
        return False  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a), 1, 64)
    return s.containsDuplicate(a)
