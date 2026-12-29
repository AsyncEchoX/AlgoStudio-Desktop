class Solution:  # @4 封装本题解法。
    def lastRemaining(self, n: int) -> int:  # @5
        sizes = [0] * (32)  # @6
        depth = 0  # @7
        size = n  # @8
        while size > 1:  # @9
            size //= 2  # @10
            sizes[depth] = size  # @11
            depth += 1  # @12
        pos = 1  # @14
        while depth > 0:  # @15
            depth -= 1  # @16
            m = sizes[depth]  # @17
            original = m + 1 - pos  # @18
            pos = 2 * original  # @19
        return pos  # @21
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000000)
    return s.lastRemaining(a)
