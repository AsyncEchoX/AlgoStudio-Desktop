class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def totalNQueens(self, n: int) -> int:  # @5
        cols = [False] * n  # @6
        diag = [False] * (2 * n - 1)  # @7
        anti = [False] * (2 * n - 1)  # @8
        path = []  # @9
        answer = self.place(n, cols, diag, anti, path)  # @10
        return answer  # @11

    def place(self, n: int, cols: list[bool], diag: list[bool], anti: list[bool], path: list[int]) -> int:  # @14
        row = len(path)  # @15
        if row == n:  # @16
            return 1  # @17
        total = 0  # @19
        for col in range(n):  # @20
            a = row - col + n - 1  # @21
            b = row + col  # @22
            attacked = cols[col] or diag[a] or anti[b]  # @23
            if attacked:  # @24
                continue  # @25
            cols[col] = True  # @27
            diag[a] = True  # @28
            anti[b] = True  # @29
            path.append(col)  # @30
            count = self.place(n, cols, diag, anti, path)  # @31
            total += count  # @32
            path.pop()  # @33
            cols[col] = False  # @34
            diag[a] = False  # @35
            anti[b] = False  # @36
        return total  # @38
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 9, "n 取值为 1 至 9。")
    return s.totalNQueens(n)
