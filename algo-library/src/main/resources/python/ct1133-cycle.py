class Solution:  # @4 封装本题解法。
    def findRotateSteps(self, ring: str, key: str) -> int:  # @5
        n = len(ring)  # @6
        m = len(key)  # @7
        inf = 1000000  # @8
        dp = [0] * (n)  # @9
        for i in range(1, n):  # @10
            dp[i] = inf  # @11
        for k in range(0, m):  # @13
            rounds = 2 * n  # @14
            for step in range(0, rounds):  # @15
                j = step % n  # @16
                prev = (j + n - 1) % n  # @17
                dp[j] = min(dp[j], dp[prev] + 1)  # @18
            for step in range(0, rounds):  # @20
                j = n - 1 - step % n  # @21
                prev = (j + 1) % n  # @22
                dp[j] = min(dp[j], dp[prev] + 1)  # @23
            for j in range(0, n):  # @25
                if ring[j] == key[k]:  # @26
                    dp[j] += 1  # @27
                else:  # @28
                    dp[j] = inf  # @29
        ans = inf  # @33
        for i in range(0, n):  # @34
            ans = min(ans, dp[i])  # @35
        return ans  # @37
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,20)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,20)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    data.check(all(x in a for x in b),"目标字母必须在环上。")
    return s.findRotateSteps(a, b)
