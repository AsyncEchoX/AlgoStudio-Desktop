class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMinArrowShots(self, points: list[list[int]]) -> int:  # @5
        if len(points) == 0:  # @6
            return 0  # @7
        points.sort(key=lambda row: row[0])  # @9
        groups = 1  # @10
        right = points[0][1]  # @11
        for i in range(1, len(points)):  # @12
            if points[i][0] > right:  # @13
                groups += 1  # @14
                right = points[i][1]  # @15
            else:  # @16
                right = min(right, points[i][1])  # @17
        return groups  # @20
# %%
def solve(data, s):
    points = data.grid()
    data.check(len(points) <= 48, "最多 48 组端点。")
    for point in points:
        data.check(len(point) == 2 and point[0] < point[1], "每组输入严格递增的两个端点。")
    return s.findMinArrowShots(points)
