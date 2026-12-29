class Solution:  # @4 封装本题解法。
    def isIdealPermutation(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        high = nums[0]  # @7
        for j in range(2, n):  # @8
            high = max(high, nums[j - 2])  # @9
            if high > nums[j]:  # @10
                return False  # @11
        return True  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,0,99)
    data.check(len(set(a))==len(a),"元素不能重复。")
    data.check(max(a)<len(a),"数值必须小于数组长度。")
    return s.isIdealPermutation(a)
