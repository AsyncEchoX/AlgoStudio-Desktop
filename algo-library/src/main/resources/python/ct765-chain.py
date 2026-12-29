class Solution:  # @4 封装本题解法。
    def minDeletionSize(self, strs: list[str]) -> int:  # @5
        m = len(strs)  # @6
        n = len(strs[0])  # @7
        dp = [0] * (n)  # @8
        best = 0  # @9
        for j in range(0, n):  # @10
            dp[j] = 1  # @11
            for i in range(0, j):  # @12
                ok = True  # @13
                for r in range(0, m):  # @14
                    w = strs[r]  # @15
                    if w[i] > w[j]:  # @16
                        ok = False  # @17
                        break  # @18
                if ok:  # @21
                    dp[j] = max(dp[j], dp[i] + 1)  # @22
            best = max(best, dp[j])  # @25
        return n - best  # @27
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,8)
    for w in a:
        data.range(len(w),1,9)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    data.check(all(len(w)==len(a[0]) for w in a),"各行应等长。")
    return s.minDeletionSize(a)
