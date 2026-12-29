class Solution:  # @4 封装解法，每次处理一组独立输入。
    def fixedPoint(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        for i in range(0, n):  # @7
            if nums[i] == i:  # @8
                return i  # @9
            if nums[i] > i:  # @11
                break  # @12
        return -1  # @15
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=48,"数据尺寸无效。")
    for x in a: data.range(x,-2147483648,2147483647)
    data.check(all(x<y for x,y in zip(a,a[1:])),"需要严格递增。")
    return s.fixedPoint(a)
