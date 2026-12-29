class Solution:  # @4 封装本题解法。
    def sortNatural(self, nums: list[int]) -> None:  # @5
        n = len(nums)  # @6
        for start in range(0, n):  # @7
            if nums[start] != start + 1:  # @8
                carry = nums[start]  # @9
                pos = -1  # @10
                while pos != start:  # @11
                    pos = carry - 1  # @12
                    old = nums[pos]  # @13
                    nums[pos] = carry  # @14
                    carry = old  # @15
        return  # @19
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
