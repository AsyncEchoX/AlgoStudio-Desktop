class Solution:  # @4 封装本题解法。
    def kthGrammar(self, n: int, k: int) -> int:  # @5
        value = 0  # @6
        x = k - 1  # @7
        while x > 0:  # @8
            value ^= 1  # @9
            x &= x - 1  # @10
        return value  # @12
# %%
def solve(data, s):
    a = data.range(data.num(),1,30)
    b = data.range(data.num(),1,536870912)
    data.check(b<=(1<<(a-1)),"列号超过行长。")
    return s.kthGrammar(a, b)
