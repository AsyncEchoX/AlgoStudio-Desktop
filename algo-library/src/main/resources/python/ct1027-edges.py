class Solution:  # @4 封装本题解法。
    def countPalindromicSubsequences(self, s: str) -> int:  # @5
        n = len(s)  # @6
        mod = 1000000007  # @7
        dp = [[0] * (n) for _ in range(n)]  # @8
        for i in range(n - 1, 0 - 1, -1):  # @9
            first = [0] * (4)  # @10
            last = [0] * (4)  # @11
            for j in range(i, n):  # @12
                x = ord(s[j]) - ord('a')  # @13
                if first[x] == 0:  # @14
                    first[x] = j + 1  # @15
                last[x] = j + 1  # @17
                for k in range(0, 4):  # @18
                    if first[k] > 0:  # @19
                        add = 1  # @20
                        if first[k] < last[k]:  # @21
                            add += 1 + dp[first[k]][last[k] - 2]  # @22
                        dp[i][j] = (dp[i][j] + add) % mod  # @24
        return dp[0][n - 1]  # @29
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,96)
    data.check(all(ch in "abcd" for ch in a),"请检查字符串字符。")
    return s.countPalindromicSubsequences(a)
