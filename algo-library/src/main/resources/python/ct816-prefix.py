class Solution:  # @4 封装本题解法。
    def rangeBitwiseAnd(self, left: int, right: int) -> int:  # @5
        shift = 0  # @6
        while left != right:  # @7
            left >>= 1  # @8
            right >>= 1  # @9
            shift += 1  # @10
        return left << shift  # @12
# %%
def solve(data, s):
    a = data.range(data.num(),0,2147483647)
    b = data.range(data.num(),0,2147483647)
    data.check(a<=b,"左端不能超过右端。")
    return s.rangeBitwiseAnd(a, b)
