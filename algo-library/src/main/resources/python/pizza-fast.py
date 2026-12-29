class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def ways(self, pizza: list[list[str]], k: int) -> int:  # @5
        m = len(pizza)  # @6
        n = len(pizza[0])  # @7
        mod = 1000000007  # @8
        firstRow = [[0] * (n + 1) for _ in range(m + 1)]  # @9
        firstCol = [[0] * (n + 1) for _ in range(m + 1)]  # @10
        dp = [[0] * n for _ in range(m)]  # @11
        for i in range(m - 1, -1, -1):  # @12
            for j in range(n - 1, -1, -1):  # @13
                if pizza[i][j] == 'A' or firstRow[i][j + 1] == i + 1:  # @14
                    firstRow[i][j] = i + 1  # @15
                else:  # @16
                    firstRow[i][j] = firstRow[i + 1][j]  # @17
                if pizza[i][j] == 'A' or firstCol[i + 1][j] == j + 1:  # @19
                    firstCol[i][j] = j + 1  # @20
                else:  # @21
                    firstCol[i][j] = firstCol[i][j + 1]  # @22
                if firstRow[i][j] > 0:  # @24
                    dp[i][j] = 1  # @25
        for parts in range(2, k + 1):  # @29
            down = [[0] * (n + 1) for _ in range(m + 1)]  # @30
            across = [[0] * (n + 1) for _ in range(m + 1)]  # @31
            for i in range(m - 1, -1, -1):  # @32
                for j in range(n - 1, -1, -1):  # @33
                    down[i][j] = (down[i + 1][j] + dp[i][j]) % mod  # @34
                    across[i][j] = (across[i][j + 1] + dp[i][j]) % mod  # @35
            for i in range(m):  # @38
                for j in range(n):  # @39
                    r = firstRow[i][j]  # @40
                    c = firstCol[i][j]  # @41
                    if r > 0:  # @42
                        dp[i][j] = (down[r][j] + across[i][c]) % mod  # @43
        return dp[0][0]  # @48
# %%
def solve(data, s):
    pizza = data.chars()
    k = data.num()
    data.check(1 <= k and k <= 7, "k 取值为 1 至 7。")
    data.check(1 <= len(pizza) and len(pizza) <= 7, "行数应为 1 至 7。")
    for rowIn in pizza:
        data.check(1 <= len(rowIn) and len(rowIn) <= 7, "每行最多 7 格。")
        for chIn in rowIn:
            data.check(chIn == 'A' or chIn == '.', "每格只允许 A 或点号。")
    return s.ways(pizza, k)
