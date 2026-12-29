class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def multiply(self, a: list[list[int]], bmat: list[list[int]]) -> list[list[int]]:  # @5
        m = len(a)  # @6
        k = len(bmat)  # @7
        n = len(bmat[0])  # @8
        columns = []  # @9
        for x in range(k):  # @10
            columns.append([])  # @11
            for j in range(n):  # @12
                if bmat[x][j] != 0:  # @13
                    columns[x].append(j)  # @14
        result = [[0] * n for _ in range(m)]  # @18
        for i in range(m):  # @19
            for h in range(k):  # @20
                if a[i][h] == 0:  # @21
                    continue  # @22
                for col in columns[h]:  # @24
                    result[i][col] += a[i][h] * bmat[h][col]  # @25
        return result  # @29
# %%
def solve(data, s):
    a = data.grid()
    bmat = data.grid()
    data.check(1 <= len(a) and len(a) <= 7, "矩阵行数超出范围。")
    for rowCheck in a:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-100 <= cell and cell <= 100, "请检查矩阵中的值。")
    data.check(1 <= len(bmat) and len(bmat) <= 7, "矩阵行数超出范围。")
    for rowCheck in bmat:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-100 <= cell and cell <= 100, "请检查矩阵中的值。")
    data.check(len(a[0]) == len(bmat), "A 的列数必须等于 B 的行数。")
    return s.multiply(a, bmat)
