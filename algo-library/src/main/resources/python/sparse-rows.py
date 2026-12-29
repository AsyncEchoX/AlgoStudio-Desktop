class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def multiply(self, a: list[list[int]], bmat: list[list[int]]) -> list[list[int]]:  # @5
        n = len(bmat[0])  # @6
        result = [[0] * n for _ in range(len(a))]  # @7
        for i in range(len(a)):  # @8
            for h in range(len(bmat)):  # @9
                factor = a[i][h]  # @10
                if factor == 0:  # @11
                    continue  # @12
                for j in range(n):  # @14
                    result[i][j] += factor * bmat[h][j]  # @15
        return result  # @19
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
