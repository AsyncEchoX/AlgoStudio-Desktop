class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numTimesAllBlue(self, flips: list[int]) -> int:  # @5
        n = len(flips)  # @6
        count = 0  # @7
        right = 0  # @8
        for i in range(0, n):  # @9
            right = max(right, flips[i])  # @10
            if right == i + 1:  # @11
                count += 1  # @12
        return count  # @15
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,1,32)
    data.check(sorted(a)==list(range(1,len(a)+1)),"必须为排列。")
    return s.numTimesAllBlue(a)
