class Solution:  # @4 封装本题解法。
    def findRotateSteps(self, ring: str, key: str) -> int:  # @5
        n = len(ring)  # @6
        m = len(key)  # @7
        inf = 1000000  # @8
        dp = [0] * (n)  # @9
        for i in range(1, n):  # @10
            dp[i] = inf  # @11
        for k in range(0, m):  # @13
            next = [0] * (n)  # @14
            for j in range(0, n):  # @15
                next[j] = inf  # @16
                if ring[j] == key[k]:  # @17
                    for i in range(0, n):  # @18
                        gap = abs(i - j)  # @19
                        dist = min(gap, n - gap)  # @20
                        next[j] = min(next[j], dp[i] + dist + 1)  # @21
            dp = next  # @25
        ans = inf  # @27
        for i in range(0, n):  # @28
            ans = min(ans, dp[i])  # @29
        return ans  # @31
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
