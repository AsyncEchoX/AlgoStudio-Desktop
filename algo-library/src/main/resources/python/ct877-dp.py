class Solution:  # @4 封装本题解法。
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:  # @5
        mod = 1000000007  # @6
        ways = [0] * (n + 1)  # @7
        ways[0] = 1  # @8
        for size in range(1, goal + 1):  # @9
            top = min(size, n)  # @10
            for j in range(top, 1 - 1, -1):  # @11
                fresh = ways[j - 1] * (n - j + 1)  # @12
                old = ways[j] * max(0, j - k)  # @13
                ways[j] = (fresh + old) % mod  # @14
            ways[0] = 0  # @16
        return ways[n]  # @18
# %%
def solve(data, s):
    a = data.range(data.num(),1,100)
    b = data.range(data.num(),1,100)
    c = data.range(data.num(),0,99)
    data.check(a<=b and c<a,"请核对播放长度和最小间隔。")
    return s.numMusicPlaylists(a, b, c)
