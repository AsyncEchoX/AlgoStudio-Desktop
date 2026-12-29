class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findCircleNum(self, matrix: list[list[int]]) -> int:  # @5
        n = len(matrix)  # @6
        parent = [0] * n  # @7
        size = [0] * n  # @8
        count = n  # @9
        for i in range(n):  # @10
            parent[i] = i  # @11
            size[i] = 1  # @12
        for i in range(n):  # @14
            for j in range(i + 1, n):  # @15
                if matrix[i][j] == 0:  # @16
                    continue  # @17
                a = self.rootOf(parent, i)  # @19
                b = self.rootOf(parent, j)  # @20
                if a == b:  # @21
                    continue  # @22
                if size[a] < size[b]:  # @24
                    tmp = a  # @25
                    a = b  # @26
                    b = tmp  # @27
                parent[b] = a  # @29
                size[a] += size[b]  # @30
                count -= 1  # @31
        return count  # @34

    def rootOf(self, parent: list[int], u: int) -> int:  # @37
        while u != parent[u]:  # @38
            parent[u] = parent[parent[u]]  # @39
            u = parent[u]  # @40
        return u  # @42
# %%
def solve(data, s):
    matrix = data.grid()
    data.check(1 <= len(matrix) and len(matrix) <= 12, "矩阵行数超出范围。")
    for rowCheck in matrix:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 12, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    data.check(len(matrix) == len(matrix[0]), "必须是方阵。")
    for rIn in range(len(matrix)):
        data.check(matrix[rIn][rIn] == 1, "对角线必须为一。")
        for cIn in range(rIn):
            data.check(matrix[rIn][cIn] == matrix[cIn][rIn], "无向连接必须对称。")
    return s.findCircleNum(matrix)
