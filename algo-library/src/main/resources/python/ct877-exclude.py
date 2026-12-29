class Solution:  # @4 封装本题解法。
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:  # @5
        mod = 1000000007  # @6
        choose = [0] * (n + 1)  # @7
        choose[0] = 1  # @8
        for i in range(1, n + 1):  # @9
            for j in range(i, 1 - 1, -1):  # @10
                choose[j] = (choose[j] + choose[j - 1]) % mod  # @11
        total = 0  # @14
        for used in range(1, n + 1):  # @15
            ways = choose[used]  # @16
            for i in range(0, goal):  # @17
                available = max(0, used - min(i, k))  # @18
                ways = ways * available % mod  # @19
            if (n - used) % 2 == 0:  # @21
                total = (total + ways) % mod  # @22
            else:  # @23
                total = (total + mod - ways) % mod  # @24
        return total  # @27
# %%
def solve(data, s):
    a = data.range(data.num(),1,100)
    b = data.range(data.num(),1,100)
    c = data.range(data.num(),0,99)
    data.check(a<=b and c<a,"请核对播放长度和最小间隔。")
    return s.numMusicPlaylists(a, b, c)
