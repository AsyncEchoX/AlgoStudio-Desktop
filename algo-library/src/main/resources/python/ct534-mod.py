class Solution:  # @4 封装本题解法。
    def canWinNim(self, n: int) -> bool:  # @5
        rest = n % 4  # @6
        win = rest != 0  # @7
        return win  # @8
# %%
def solve(data, s):
    return s.canWinNim(data.range(data.num(),1,120))
