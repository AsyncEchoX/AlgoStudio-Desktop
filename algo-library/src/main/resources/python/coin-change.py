class Solution:  # @4 把解法和辅助方法放在同一类中。
    def coinChange(self, coins: list[int], amount: int) -> int:  # @5
        inf = amount + 1  # @6
        dp = [0] * (amount + 1)  # @7
        last = [0] * (amount + 1)  # @8
        dp[:] = [inf] * len(dp)  # @9
        dp[0] = 0  # @10
        for a in range(1, amount + 1):  # @11
            for i in range(len(coins)):  # @12
                c = coins[i]  # @13
                if c > a:  # @14
                    continue  # @15
                if dp[a - c] == inf:  # @17
                    continue  # @18
                candidate = dp[a - c] + 1  # @20
                if candidate < dp[a]:  # @21
                    dp[a] = candidate  # @22
                    last[a] = c  # @23
        if dp[amount] == inf:  # @27
            return -1  # @28
        plan = []  # @30
        a = amount  # @- 把右侧计算结果保存到 a。
        while a > 0:  # @31
            plan.append(last[a])  # @32
            a -= last[a]  # @- 更新 a，供下一步使用。
        return dp[amount]  # @34
# %%
def solve(data, s):
    coins = data.ints()
    amount = data.range(data.num(), 0, 60)
    data.check(len(coins) <= 10 and all(x > 0 for x in coins) and len(set(coins)) == len(coins), '请输入至多 10 种互不相同的正面额')
    return s.coinChange(coins, amount)
