class Solution:  # @4 封装本题解法。
    def sortNatural(self, nums: list[int]) -> None:  # @5
        n = len(nums)  # @6
        for i in range(0, n):  # @7
            while nums[i] != i + 1:  # @8
                value = nums[i]  # @9
                j = value - 1  # @10
                nums[i] = nums[j]  # @11
                nums[j] = value  # @12
        return  # @15
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,1,100)
    data.check(len(set(a))==len(a),"元素不能重复。")
    data.check(max(a)<=len(a),"数值不超过长度。")
    s.sortNatural(a)
    return a
