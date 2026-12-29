class Solution:  # @4 封装本题解法。
    def kthGrammar(self, n: int, k: int) -> int:  # @5
        value = 0  # @6
        while n > 1:  # @7
            half = 1 << (n - 2)  # @8
            if k > half:  # @9
                k -= half  # @10
                value ^= 1  # @11
            n -= 1  # @13
        return value  # @15
# %%
def solve(data, s):
    a = data.range(data.num(),1,30)
    b = data.range(data.num(),1,536870912)
    data.check(b<=(1<<(a-1)),"列号超过行长。")
    return s.kthGrammar(a, b)
