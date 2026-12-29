class Solution:  # @4 封装本题解法。
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:  # @5
        m = len(dungeon)  # @6
        n = len(dungeon[0])  # @7
        need = [0] * (n + 1)  # @8
        for j in range(0, n + 1):  # @9
            need[j] = 1000000  # @10
        need[n - 1] = 1  # @12
        for i in range(m - 1, 0 - 1, -1):  # @13
            for j in range(n - 1, 0 - 1, -1):  # @14
                after = min(need[j], need[j + 1])  # @15
                before = after - dungeon[i][j]  # @16
                need[j] = max(1, before)  # @17
        return need[0]  # @20
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,12)
    data.range(len(a[0]),1,12)
    for row in a:
        for v in row:
            data.range(v,-1000,1000)
    return s.calculateMinimumHP(a)
