class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def translateNum(self, num: int) -> int:  # @5
        text = str(num)  # @6
        dp = [0] * (len(text) + 1)  # @7
        dp[0] = 1  # @8
        dp[1] = 1  # @9
        for i in range(2, len(text) + 1):  # @10
            dp[i] = dp[i - 1]  # @11
            pair = int(text[i - 2]) * 10 + int(text[i - 1])  # @12
            if 10 <= pair and pair <= 25:  # @13
                dp[i] += dp[i - 2]  # @14
        return dp[len(text)]  # @17
# %%
def solve(data, s):
    num = data.num()
    data.check(0 <= num and num <= 2147483647, "num 取值为 0 至 2147483647。")
    return s.translateNum(num)
