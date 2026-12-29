class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numPairsDivisibleBy60(self, time: list[int]) -> int:  # @5
        n = len(time)  # @6
        freq = [0] * (60)  # @7
        ans = 0  # @8
        for i in range(0, n):  # @9
            r = time[i] % 60  # @10
            need = (60 - r) % 60  # @11
            ans += freq[need]  # @12
            freq[r] += 1  # @13
        return ans  # @15
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=120,"数据尺寸无效。")
    for x in a: data.range(x,1,500)
    return s.numPairsDivisibleBy60(a)
