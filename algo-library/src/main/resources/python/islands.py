class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.d = [-1, 0, 1, 0, -1]  # @5

    def numIslands(self, grid: list[list[str]]) -> int:  # @7
        count = 0  # @8
        for r in range(len(grid)):  # @9
            for c in range(len(grid[r])):  # @10
                if grid[r][c] == '1':  # @11
                    count += 1  # @12
                    self.fill(grid, r, c)  # @13
        return count  # @17

    def fill(self, a: list[list[str]], r: int, c: int) -> None:  # @20
        a[r][c] = '2'  # @21
        for i in range(4):  # @22
            x, y = r + self.d[i], c + self.d[i + 1]  # @23
            if x < 0 or x >= len(a) or y < 0 or y >= len(a[0]):  # @24
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            if a[x][y] == '1':  # @25
                self.fill(a, x, y)  # @- 从当前陆地出发，标记整座岛，避免在后续扫描中重复计数。
        return  # @27
# %%
def solve(data, s):
    g = data.chars()
    data.check(len(g) <= 8 and (len(g) == 0 or len(g[0]) <= 8), '最多 8 × 8 格')
    for row in g:
        data.check(re.fullmatch('[01]+', ''.join(row)), '每行只含 0、1，行间用空格分隔')
    return s.numIslands(g)
