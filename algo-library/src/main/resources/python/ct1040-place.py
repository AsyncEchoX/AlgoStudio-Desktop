class Solution:  # @4 封装本题解法。
    def isIdealPermutation(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        for i in range(0, n):  # @7
            delta = nums[i] - i  # @8
            if delta < -1 or delta > 1:  # @9
                return False  # @10
        return True  # @13
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,0,99)
    data.check(len(set(a))==len(a),"元素不能重复。")
    data.check(max(a)<len(a),"数值必须小于数组长度。")
    return s.isIdealPermutation(a)
