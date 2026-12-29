class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minCost(self, costs: list[list[int]]) -> int:  # @5
        memo = [[0] * 4 for _ in range(len(costs))]  # @6
        answer = self.paint(costs, 0, 3, memo)  # @7
        return answer  # @8

    def paint(self, costs: list[list[int]], index: int, prev: int, memo: list[list[int]]) -> int:  # @11
        if index == len(costs):  # @12
            return 0  # @13
        if memo[index][prev] > 0:  # @15
            return memo[index][prev]  # @16
        best = 1000000000  # @18
        for color in range(3):  # @19
            if color != prev:  # @20
                rest = self.paint(costs, index + 1, color, memo)  # @21
                best = min(best, costs[index][color] + rest)  # @22
        memo[index][prev] = best  # @25
        return best  # @26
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
