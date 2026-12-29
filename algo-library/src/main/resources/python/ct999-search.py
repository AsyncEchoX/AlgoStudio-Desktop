class Solution:  # @4 封装本题解法。
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:  # @5
        m = len(dungeon)  # @6
        n = len(dungeon[0])  # @7
        lo = 1  # @8
        hi = 1 + (m + n - 1) * 1000  # @9
        while lo < hi:  # @10
            mid = (lo + hi) // 2  # @11
            hp = [0] * (n + 1)  # @12
            hp[1] = mid  # @13
            for i in range(0, m):  # @14
                for j in range(1, n + 1):  # @15
                    prev = max(hp[j], hp[j - 1])  # @16
                    if prev > 0:  # @17
                        hp[j] = max(0, prev + dungeon[i][j - 1])  # @18
            if hp[n] > 0:  # @22
                hi = mid  # @23
            else:  # @24
                lo = mid + 1  # @25
        return lo  # @28
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,12)
    data.range(len(a[0]),1,12)
    for row in a:
        for v in row:
            data.range(v,-1000,1000)
    return s.calculateMinimumHP(a)
