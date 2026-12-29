class Solution:  # @4 封装本题解法。
    def maxRepeating(self, sequence: str, word: str) -> int:  # @5
        n = len(sequence)  # @6
        m = len(word)  # @7
        best = 0  # @8
        dp = [0] * (n + 1)  # @9
        for i in range(m, n + 1):  # @10
            hit = sequence.startswith(word, i - m)  # @11
            if hit:  # @12
                dp[i] = dp[i - m] + 1  # @13
                best = max(best, dp[i])  # @14
        return best  # @17
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,48)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,16)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.maxRepeating(a, b)
