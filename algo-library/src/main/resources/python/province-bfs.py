from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findCircleNum(self, matrix: list[list[int]]) -> int:  # @5
        n = len(matrix)  # @6
        seen = [False] * n  # @7
        count = 0  # @8
        queue = deque()  # @9
        for start in range(n):  # @10
            if seen[start]:  # @11
                continue  # @12
            count += 1  # @14
            seen[start] = True  # @15
            queue.append(start)  # @16
            while len(queue) > 0:  # @17
                u = queue[0]  # @18
                queue.popleft()  # @19
                for v in range(n):  # @20
                    if matrix[u][v] == 1 and not seen[v]:  # @21
                        seen[v] = True  # @22
                        queue.append(v)  # @23
        return count  # @28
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
