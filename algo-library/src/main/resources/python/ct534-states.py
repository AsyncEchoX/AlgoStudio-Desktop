class Solution:  # @4 封装本题解法。
    def canWinNim(self, n: int) -> bool:  # @5
        win = [False] * (n + 1)  # @6
        for i in range(1, n + 1):  # @7
            for take in range(1, min(3, i) + 1):  # @8
                if not win[i - take]:  # @9
                    win[i] = True  # @10
                    break  # @11
        return win[n]  # @15
# %%
def solve(data, s):
    return s.canWinNim(data.range(data.num(),1,120))
