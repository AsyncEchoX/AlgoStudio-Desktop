class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxChunksToSorted(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        stack = []  # @7
        for i in range(0, n):  # @8
            x = nums[i]  # @9
            high = x  # @10
            while stack and stack[-1] > x:  # @11
                high = max(high,stack.pop())  # @12
            stack.append(high)  # @14
        return len(stack)  # @16
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=18,"数据尺寸无效。")
    for x in a: data.range(x,0,17)
    data.check(sorted(a)==list(range(len(a))),"必须为零起始排列。")
    return s.maxChunksToSorted(a)
