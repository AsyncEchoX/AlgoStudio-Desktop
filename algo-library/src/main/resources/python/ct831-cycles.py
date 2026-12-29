class Solution:  # @4 封装解法，每次处理一组独立输入。
    def transpose(self, grid: list[list[int]]) -> list[list[int]]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        out = [[0] * (m) for _ in range(n)]  # @8
        size = m * n  # @9
        flat = [0] * (size)  # @10
        for i in range(0, size):  # @11
            flat[i] = grid[i // n][i % n]  # @12
        used = [0] * (size)  # @14
        for start in range(0, size):  # @15
            if used[start] == 0:  # @16
                pos = start  # @17
                carry = flat[pos]  # @18
                while used[pos] == 0:  # @19
                    dest = (pos % n) * m + pos // n  # @20
                    old = flat[dest]  # @21
                    flat[dest] = carry  # @22
                    used[pos] = 1  # @23
                    carry = old  # @24
                    pos = dest  # @25
        for i in range(0, size):  # @29
            out[i // m][i % m] = flat[i]  # @30
        return out  # @32
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, -2147483648, 2147483647)
    return s.transpose(a)
