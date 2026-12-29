class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def ways(self, pizza: list[list[str]], k: int) -> int:  # @5
        m = len(pizza)  # @6
        n = len(pizza[0])  # @7
        apples = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(m - 1, -1, -1):  # @9
            for j in range(n - 1, -1, -1):  # @10
                apples[i][j] = apples[i + 1][j] + apples[i][j + 1] - apples[i + 1][j + 1]  # @11
                if pizza[i][j] == 'A':  # @12
                    apples[i][j] += 1  # @13
        memo = [[0] * n for _ in range((k + 1) * m)]  # @17
        for r in range(len(memo)):  # @18
            memo[r][:] = [-1] * len(memo[r])  # @19
        total = self.cutWays(apples, 0, 0, k, memo)  # @21
        return total  # @22

    def cutWays(self, apples: list[list[int]], i: int, j: int, parts: int, memo: list[list[int]]) -> int:  # @25
        if apples[i][j] < parts:  # @26
            return 0  # @27
        if parts == 1:  # @29
            return 1  # @30
        m = len(apples) - 1  # @32
        n = len(apples[0]) - 1  # @33
        indexRow = parts * m + i  # @34
        if memo[indexRow][j] >= 0:  # @35
            return memo[indexRow][j]  # @36
        total = 0  # @38
        for r in range(i + 1, m):  # @39
            if apples[i][j] > apples[r][j]:  # @40
                waysBelow = self.cutWays(apples, r, j, parts - 1, memo)  # @41
                total = (total + waysBelow) % 1000000007  # @42
        for c in range(j + 1, n):  # @45
            if apples[i][j] > apples[i][c]:  # @46
                waysRight = self.cutWays(apples, i, c, parts - 1, memo)  # @47
                total = (total + waysRight) % 1000000007  # @48
        memo[indexRow][j] = total  # @51
        return total  # @52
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
