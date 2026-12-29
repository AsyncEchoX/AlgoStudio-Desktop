class Solution:  # @4 封装解法，每次处理一组独立输入。
    def guessNumber(self, n: int, guess) -> int:  # @5
        lo = 1  # @6
        hi = n  # @7
        while lo <= hi:  # @8
            g = lo + (hi - lo) // 2  # @9
            reply = guess(g)  # @10
            if reply == 0:  # @11
                return g  # @12
            if reply > 0:  # @14
                lo = g + 1  # @15
            else:  # @17
                hi = g - 1  # @18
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
