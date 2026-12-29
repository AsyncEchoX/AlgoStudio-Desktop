class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def leastBricks(self, wall: list[list[int]]) -> int:  # @5
        freq = {}  # @6
        best = 0  # @7
        for row in wall:  # @8
            pos = 0  # @9
            for i in range(len(row) - 1):  # @10
                pos += row[i]  # @11
                freq[pos] = freq.get(pos, 0) + 1  # @12
                best = max(best, freq[pos])  # @13
        return len(wall) - best  # @16
# %%
def solve(data, s):
    rowText = data.line().strip()
    wall = [] if rowText == '[]' else [data.numbers(row) for row in rowText.replace('；', ';').split(';')]
    data.check(len(wall) <= 64 and all(1 <= len(row) <= 64 for row in wall), "每行应有 1 至 64 个整数，最多 64 行。")
    data.check(1 <= len(wall) and len(wall) <= 12, "墙高应在 1 至 12 之间。")
    width = 0
    for rowIn in wall:
        data.check(1 <= len(rowIn) and len(rowIn) <= 12, "每行 1 至 12 块砖。")
        totalIn = 0
        for brickIn in rowIn:
            data.check(1 <= brickIn and brickIn <= 1000000, "每块砖宽度为 1 到一百万。")
            totalIn += brickIn
        data.check(width == 0 or width == totalIn, "每一行必须等宽。")
        width = totalIn
    return s.leastBricks(wall)
