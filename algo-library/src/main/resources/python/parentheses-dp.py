class Solution:  # @4 把解法和辅助方法放在同一类中。
    def generateParenthesis(self, n: int) -> list[str]:  # @5
        dp = []  # @6
        dp.append([''])  # @7
        for pairs in range(1, n + 1):  # @8
            row = []  # @9
            for inside in range(pairs - 1, -1, -1):  # @10
                outside = pairs - 1 - inside  # @11
                for a in dp[inside]:  # @12
                    for b in dp[outside]:  # @13
                        text = '(' + a + ')' + b  # @14
                        row.append(text)  # @15
            dp.append(row)  # @19
        return dp[n]  # @21
# %%
def solve(data, s):
    return s.generateParenthesis(data.range(data.num(), 1, 5))
