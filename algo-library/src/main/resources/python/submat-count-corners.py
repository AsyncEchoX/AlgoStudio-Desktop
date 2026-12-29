class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numSubmatrixSumTarget(self, matrix: list[list[int]], target: int) -> int:  # @5
        m = len(matrix)  # @6
        n = len(matrix[0])  # @7
        prefix = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(m):  # @9
            for j in range(n):  # @10
                prefix[i + 1][j + 1] = matrix[i][j] + prefix[i][j + 1] + prefix[i + 1][j] - prefix[i][j]  # @11
        answer = 0  # @14
        for top in range(m):  # @15
            for bottom in range(top + 1, m + 1):  # @16
                for left in range(n):  # @17
                    for right in range(left + 1, n + 1):  # @18
                        total = prefix[bottom][right] - prefix[top][right] - prefix[bottom][left] + prefix[top][left]  # @19
                        if total == target:  # @20
                            answer += 1  # @21
        return answer  # @27
# %%
def solve(data, s):
    matrix = data.grid()
    target = data.num()
    data.check(1 <= len(matrix) and len(matrix) <= 7, "矩阵行数超出范围。")
    for rowCheck in matrix:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-1000 <= cell and cell <= 1000, "请检查矩阵中的值。")
    data.check(-100000 <= target and target <= 100000, "target 取值为 -100000 至 100000。")
    return s.numSubmatrixSumTarget(matrix, target)
