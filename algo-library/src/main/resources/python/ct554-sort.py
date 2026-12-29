class Solution:  # @4 封装解法，每次处理一组独立输入。
    def containsDuplicate(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        a = nums.copy()  # @7
        a.sort()  # @8
        for i in range(1, n):  # @9
            if a[i] == a[i-1]:  # @10
                return True  # @11
        return False  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a), 1, 64)
    return s.containsDuplicate(a)
