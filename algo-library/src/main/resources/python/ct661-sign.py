class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        for i in range(0, n):  # @7
            j = abs(nums[i]) - 1  # @8
            nums[j] = -abs(nums[j])  # @9
        out = []  # @11
        for i in range(0, n):  # @12
            if nums[i] > 0:  # @13
                out.append(i + 1)  # @14
        return out  # @17
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,1,32)
    for x in a: data.range(x,1,len(a))
    return s.findDisappearedNumbers(a)
