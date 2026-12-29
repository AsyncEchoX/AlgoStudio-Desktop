class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numTimesAllBlue(self, flips: list[int]) -> int:  # @5
        n = len(flips)  # @6
        count = 0  # @7
        on = [0] * (n + 1)  # @8
        gap = 1  # @9
        for i in range(0, n):  # @10
            on[flips[i]] = 1  # @11
            while gap <= n and on[gap] == 1:  # @12
                gap += 1  # @13
            if gap - 1 == i + 1:  # @15
                count += 1  # @16
        return count  # @19
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,1,32)
    data.check(sorted(a)==list(range(1,len(a)+1)),"必须为排列。")
    return s.numTimesAllBlue(a)
