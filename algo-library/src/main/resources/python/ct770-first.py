class Solution:  # @4 封装解法，每次处理一组独立输入。
    def longestWPI(self, hours: list[int]) -> int:  # @5
        n = len(hours)  # @6
        best = 0  # @7
        first = {}  # @8
        sum = 0  # @9
        for i in range(0, n):  # @10
            score = 1 if hours[i] > 8 else -1  # @11
            sum += score  # @12
            if sum > 0:  # @13
                best = i + 1  # @14
            else:  # @16
                if sum-1 in first:  # @17
                    best = max(best,i+1-first[sum-1])  # @18
            if sum not in first:  # @21
                first[sum]=i+1  # @22
        return best  # @25
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=36,"数据尺寸无效。")
    for x in a: data.range(x,0,24)
    return s.longestWPI(a)
