class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minCost(self, costs: list[list[int]]) -> int:  # @5
        red = 0  # @6
        blue = 0  # @7
        green = 0  # @8
        for row in costs:  # @9
            nextRed = row[0] + min(blue, green)  # @10
            nextBlue = row[1] + min(red, green)  # @11
            nextGreen = row[2] + min(red, blue)  # @12
            red = nextRed  # @13
            blue = nextBlue  # @14
            green = nextGreen  # @15
        return min(red, min(blue, green))  # @17
# %%
def solve(data, s):
    costs = data.grid()
    data.check(0 <= len(costs) and len(costs) <= 24, "矩阵行数超出范围。")
    for rowCheck in costs:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 3, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(1 <= cell and cell <= 100000, "请检查矩阵中的值。")
    data.check(len(costs) == 0 or len(costs[0]) == 3, "每座房子必须给出三种颜色的费用。")
    return s.minCost(costs)
