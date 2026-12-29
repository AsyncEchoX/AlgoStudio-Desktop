class Solution:  # @4 封装解法，每次处理一组独立输入。
    def guessNumber(self, n: int, guess) -> int:  # @5
        prefix = 0  # @6
        bit = 1 << 30  # @7
        while bit > 0:  # @8
            g = prefix + bit  # @9
            if g <= n:  # @10
                reply = guess(g)  # @11
                if reply == 0:  # @12
                    return g  # @13
                if reply > 0:  # @15
                    prefix = g  # @16
            bit >>= 1  # @19
        return -1  # @21
# %%
def solve(data, s):
    n=data.range(data.num(),1,2147483647)
    pick=data.range(data.num(),1,n)
    calls=0
    def guess(g):
        nonlocal calls
        calls+=1
        data.check(1<=g<=n and calls<=31,"猜测越界或次数过多。")
        return (pick>g)-(pick<g)
    return s.guessNumber(n,guess)
