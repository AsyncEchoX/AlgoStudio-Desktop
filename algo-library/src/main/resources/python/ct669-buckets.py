class Solution:  # @4 封装本题解法。
    def findKthNumber(self, m: int, n: int, k: int) -> int:  # @5
        limit = m * n  # @6
        freq = [0] * (limit + 1)  # @7
        for i in range(1, m + 1):  # @8
            for j in range(1, n + 1):  # @9
                x = i * j  # @10
                freq[x] += 1  # @11
        count = 0  # @14
        value = 1  # @15
        while count + freq[value] < k:  # @16
            count += freq[value]  # @17
            value += 1  # @18
        return value  # @20
# %%
def solve(data, s):
    a = data.range(data.num(),1,16)
    b = data.range(data.num(),1,16)
    c = data.range(data.num(),1,256)
    data.range(c,1,a*b)
    return s.findKthNumber(a, b, c)
