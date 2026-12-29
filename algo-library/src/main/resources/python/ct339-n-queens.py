class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def solveNQueens(self, n: int) -> list[list[str]]:  # @5
        cols = [False] * n  # @6
        diag = [False] * (2 * n - 1)  # @7
        anti = [False] * (2 * n - 1)  # @8
        path = []  # @9
        ans = []  # @10
        self.place(n, cols, diag, anti, path, ans)  # @11
        return ans  # @12

    def place(self, n: int, cols: list[bool], diag: list[bool], anti: list[bool], path: list[str], ans: list[list[str]]) -> None:  # @15
        row = len(path)  # @16
        if row == n:  # @17
            ans.append(path.copy())  # @18
            return  # @19
        for col in range(n):  # @21
            down = row - col + n - 1  # @22
            up = row + col  # @23
            attacked = cols[col] or diag[down] or anti[up]  # @24
            if attacked:  # @25
                continue  # @26
            cols[col] = True  # @28
            diag[down] = True  # @29
            anti[up] = True  # @30
            line = '.' * col + "Q" + '.' * (n - col - 1)  # @31
            path.append(line)  # @32
            self.place(n, cols, diag, anti, path, ans)  # @33
            path.pop()  # @34
            cols[col] = False  # @35
            diag[down] = False  # @36
            anti[up] = False  # @37
        return  # @39
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 8, "n 取值为 1 至 8。")
    return s.solveNQueens(n)
