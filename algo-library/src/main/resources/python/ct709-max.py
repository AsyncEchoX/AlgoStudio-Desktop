class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxChunksToSorted(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        high = -1  # @7
        count = 0  # @8
        for i in range(0, n):  # @9
            high = max(high, nums[i])  # @10
            if high == i:  # @11
                count += 1  # @12
        return count  # @15
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=18,"数据尺寸无效。")
    for x in a: data.range(x,0,17)
    data.check(sorted(a)==list(range(len(a))),"必须为零起始排列。")
    return s.maxChunksToSorted(a)
