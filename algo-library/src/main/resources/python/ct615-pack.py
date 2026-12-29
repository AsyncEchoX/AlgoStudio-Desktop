class Solution:  # @4 封装本题解法。
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:  # @5
        length = len(strs)  # @6
        zeros = [0] * (length)  # @7
        ones = [0] * (length)  # @8
        for i in range(0, length):  # @9
            w = strs[i]  # @10
            for j in range(0, len(w)):  # @11
                if w[j] == '0':  # @12
                    zeros[i] += 1  # @13
                else:  # @14
                    ones[i] += 1  # @15
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # @19
        for i in range(0, length):  # @20
            z = zeros[i]  # @21
            o = ones[i]  # @22
            for a in range(m, z - 1, -1):  # @23
                for b in range(n, o - 1, -1):  # @24
                    dp[a][b] = max(dp[a][b], 1 + dp[a - z][b - o])  # @25
        return dp[m][n]  # @29
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,9)
    for w in a:
        data.range(len(w),1,10)
        data.check(all(ch in "01" for ch in w),"请检查单词字符。")
    b = data.range(data.num(),1,15)
    c = data.range(data.num(),1,15)
    return s.findMaxForm(a, b, c)
