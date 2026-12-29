class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMinArrowShots(self, points: list[list[int]]) -> int:  # @5
        points.sort(key=lambda row: row[1])  # @6
        arrows = 0  # @7
        shot = 0  # @8
        for point in points:  # @9
            if arrows == 0 or point[0] > shot:  # @10
                arrows += 1  # @11
                shot = point[1]  # @12
        return arrows  # @15
# %%
def solve(data, s):
    points = data.grid()
    data.check(len(points) <= 48, "最多 48 组端点。")
    for point in points:
        data.check(len(point) == 2 and point[0] < point[1], "每组输入严格递增的两个端点。")
    return s.findMinArrowShots(points)
