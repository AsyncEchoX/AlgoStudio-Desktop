class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def leastBricks(self, wall: list[list[int]]) -> int:  # @5
        positions = []  # @6
        for row in wall:  # @7
            width = 0  # @8
            for i in range(len(row) - 1):  # @9
                width += row[i]  # @10
                positions.append(width)  # @11
        positions.sort()  # @14
        best = 0  # @15
        start = 0  # @16
        for i in range(len(positions)):  # @17
            if i > 0 and positions[i] != positions[i - 1]:  # @18
                start = i  # @19
            best = max(best, i - start + 1)  # @21
        return len(wall) - best  # @23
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
