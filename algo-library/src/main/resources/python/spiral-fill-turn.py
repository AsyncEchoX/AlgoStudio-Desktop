class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def generateMatrix(self, n: int) -> list[list[int]]:  # @5
        grid = [[0] * n for _ in range(n)]  # @6
        steps = [0, 1, 0, -1, 0]  # @7
        direction = 0  # @8
        i = 0  # @9
        j = 0  # @10
        for value in range(1, n * n + 1):  # @11
            grid[i][j] = value  # @12
            if value == n * n:  # @13
                break  # @14
            r = i + steps[direction]  # @16
            c = j + steps[direction + 1]  # @17
            if r < 0 or r >= n or c < 0 or c >= n or grid[r][c] != 0:  # @18
                direction = (direction + 1) % 4  # @19
            i += steps[direction]  # @21
            j += steps[direction + 1]  # @22
        return grid  # @24
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 10, "n 取值为 1 至 10。")
    return s.generateMatrix(n)
