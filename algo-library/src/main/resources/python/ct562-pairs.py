class Solution:  # @4 封装本题解法。
    def wiggleSort(self, nums: list[int]) -> None:  # @5
        nums.sort()  # @6
        n = len(nums)  # @7
        for i in range(1, n - 1, 2):  # @8
            temp = nums[i]  # @9
            nums[i] = nums[i + 1]  # @10
            nums[i + 1] = temp  # @11
        return  # @13
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    s.wiggleSort(a)
    return a
