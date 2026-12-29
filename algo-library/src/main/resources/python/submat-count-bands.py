class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numSubmatrixSumTarget(self, matrix: list[list[int]], target: int) -> int:  # @5
        m = len(matrix)  # @6
        n = len(matrix[0])  # @7
        width = max(m, n)  # @8
        height = min(m, n)  # @9
        answer = 0  # @10
        for top in range(height):  # @11
            sums = [0] * width  # @12
            for bottom in range(top, height):  # @13
                freq = {}  # @14
                freq[0] = 1  # @15
                prefix = 0  # @16
                for i in range(width):  # @17
                    value = matrix[bottom][i] if m <= n else matrix[i][bottom]  # @18
                    sums[i] += value  # @19
                    prefix += sums[i]  # @20
                    answer += freq.get(prefix - target, 0)  # @21
                    freq[prefix] = freq.get(prefix, 0) + 1  # @22
        return answer  # @26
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
