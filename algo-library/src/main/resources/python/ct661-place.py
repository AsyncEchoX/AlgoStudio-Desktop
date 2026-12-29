class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        for i in range(0, n):  # @7
            while nums[i] != nums[nums[i] - 1]:  # @8
                j = nums[i] - 1  # @9
                temp = nums[i]  # @10
                nums[i] = nums[j]  # @11
                nums[j] = temp  # @12
        out = []  # @15
        for i in range(0, n):  # @16
            if nums[i] != i + 1:  # @17
                out.append(i + 1)  # @18
        return out  # @21
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,1,32)
    for x in a: data.range(x,1,len(a))
    return s.findDisappearedNumbers(a)
