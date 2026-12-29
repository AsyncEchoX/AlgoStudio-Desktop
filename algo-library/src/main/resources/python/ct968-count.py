class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findErrorNums(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        freq = [0] * (n + 1)  # @7
        for x in nums:  # @8
            freq[x] += 1  # @9
        dup = 0  # @11
        miss = 0  # @12
        for x in range(1, n + 1):  # @13
            if freq[x] == 2:  # @14
                dup = x  # @15
            if freq[x] == 0:  # @17
                miss = x  # @18
        return [dup, miss]  # @21
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=48,"数据尺寸无效。")
    for x in a: data.range(x,1,48)
    data.check(max(a)<=len(a) and len(set(a))==len(a)-1,"需要恰好一个重复值。")
    return s.findErrorNums(a)
