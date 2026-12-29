class Solution:  # @4 封装解法，每次处理一组独立输入。
    def swimInWater(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        size = m * n  # @9
        cost = [0] * (size)  # @10
        cost = [size] * size  # @11
        cost[0] = grid[0][0]  # @12
        done = [0] * (size)  # @13
        for turn in range(0, size):  # @14
            id = -1  # @15
            for i in range(0, size):  # @16
                if done[i] == 0 and (id < 0 or cost[i] < cost[id]):  # @17
                    id = i  # @18
            done[id] = 1  # @21
            r = id // n  # @22
            c = id % n  # @23
            for d in range(0, 4):  # @24
                u = r + delta[d]  # @25
                v = c + delta[d + 1]  # @26
                if u >= 0 and u < m and v >= 0 and v < n:  # @27
                    next = u * n + v  # @28
                    alt = max(cost[id], grid[u][v])  # @29
                    cost[next] = min(cost[next], alt)  # @30
        return cost[size - 1]  # @34
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=5,"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,24)
    data.check(len(a) == len(a[0]),"矩阵必须为方阵。")
    data.check(sorted(x for row in a for x in row)==list(range(len(a)**2)),"高度必须组成排列。")
    return s.swimInWater(a)
