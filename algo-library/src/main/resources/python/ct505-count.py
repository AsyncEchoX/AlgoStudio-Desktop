class Solution:  # @4 封装本题解法。
    def majorityElement(self, nums: list[int]) -> list[int]:  # @5
        need = len(nums) // 3 + 1  # @6
        count = {}  # @7
        out = []  # @8
        for i in range(len(nums)):  # @9
            x = nums[i]  # @10
            freq = count.get(x, 0) + 1  # @11
            count[x] = freq  # @12
            if freq == need:  # @13
                out.append(x)  # @14
        out.sort()  # @17
        return out  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, "数组不能为空。")
    return s.majorityElement(a)
