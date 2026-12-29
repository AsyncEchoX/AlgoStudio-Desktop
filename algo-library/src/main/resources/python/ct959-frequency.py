class Solution:  # @4 封装解法，每次处理一组独立输入。
    def lastStoneWeight(self, stones: list[int]) -> int:  # @5
        n = len(stones)  # @6
        high = 0  # @7
        for w in stones:  # @8
            high = max(high, w)  # @9
        freq = [0] * (high + 1)  # @11
        for w in stones:  # @12
            freq[w] += 1  # @13
        left = n  # @15
        while left > 1:  # @16
            while freq[high] == 0:  # @17
                high -= 1  # @18
            freq[high] -= 1  # @20
            y = high  # @21
            while freq[y] == 0:  # @22
                y -= 1  # @23
            freq[y] -= 1  # @25
            left -= 2  # @26
            if high > y:  # @27
                freq[high - y] += 1  # @28
                left += 1  # @29
        while high > 0 and freq[high] == 0:  # @32
            high -= 1  # @33
        return high  # @35
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=30,"数据尺寸无效。")
    for x in a: data.range(x,1,1000)
    return s.lastStoneWeight(a)
