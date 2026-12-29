class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findErrorNums(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        mix = 0  # @7
        for i in range(0, n):  # @8
            mix ^= nums[i] ^ (i + 1)  # @9
        bit = mix & -mix  # @11
        a = 0  # @12
        for i in range(0, n):  # @13
            if (nums[i] & bit) != 0:  # @14
                a ^= nums[i]  # @15
            if ((i + 1) & bit) != 0:  # @17
                a ^= i + 1  # @18
        b = mix ^ a  # @21
        for x in nums:  # @22
            if x == a:  # @23
                return [a, b]  # @24
        return [b, a]  # @27
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=48,"数据尺寸无效。")
    for x in a: data.range(x,1,48)
    data.check(max(a)<=len(a) and len(set(a))==len(a)-1,"需要恰好一个重复值。")
    return s.findErrorNums(a)
