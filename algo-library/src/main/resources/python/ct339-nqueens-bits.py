class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def solveNQueens(self, n: int) -> list[list[str]]:  # @5
        ans = []  # @6
        path = []  # @7
        self.place(n, 0, 0, 0, path, ans)  # @8
        return ans  # @9

    def place(self, n: int, cols: int, rising: int, falling: int, path: list[str], ans: list[list[str]]) -> None:  # @12
        if len(path) == n:  # @13
            ans.append(path.copy())  # @14
            return  # @15
        full = (1 << n) - 1  # @17
        free = full & ~((cols | rising) | falling)  # @18
        while free != 0:  # @19
            bit = free & -free  # @20
            free -= bit  # @21
            col = 0  # @22
            while (1 << col) != bit:  # @23
                col += 1  # @24
            row = '.' * col + "Q" + '.' * (n - col - 1)  # @26
            path.append(row)  # @27
            self.place(n, cols | bit, (rising | bit) << 1, (falling | bit) >> 1, path, ans)  # @28
            path.pop()  # @29
        return  # @31
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 8, "n 取值为 1 至 8。")
    return s.solveNQueens(n)
