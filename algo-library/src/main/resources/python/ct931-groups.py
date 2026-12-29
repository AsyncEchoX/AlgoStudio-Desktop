class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numPairsDivisibleBy60(self, time: list[int]) -> int:  # @5
        n = len(time)  # @6
        freq = [0] * (60)  # @7
        ans = 0  # @8
        for i in range(0, n):  # @9
            r = time[i] % 60  # @10
            freq[r] += 1  # @11
        for i in range(0, 2):  # @13
            r = i * 30  # @14
            count = freq[r]  # @15
            pairs = count * (count - 1) // 2  # @16
            ans += pairs  # @17
        for r in range(1, 30):  # @19
            pairs = freq[r] * freq[60 - r]  # @20
            ans += pairs  # @21
        return ans  # @23
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=120,"数据尺寸无效。")
    for x in a: data.range(x,1,500)
    return s.numPairsDivisibleBy60(a)
