class Solution:  # @4 封装本题解法。
    def minWindow(self, s: str, pattern: str) -> str:  # @5
        n = len(s)  # @6
        m = len(pattern)  # @7
        best = n + 1  # @8
        start = 0  # @9
        last = [0] * (m + 1)  # @10
        last = [-1] * (m + 1)  # @11
        for i in range(0, n):  # @12
            last[0] = i  # @13
            for j in range(m, 0, -1):  # @14
                if s[i] == pattern[j - 1]:  # @15
                    last[j] = last[j - 1]  # @16
            if last[m] >= 0 and i - last[m] + 1 < best:  # @19
                start = last[m]  # @20
                best = i - start + 1  # @21
        if best > n:  # @24
            return ""  # @25
        return s[start:start + best]  # @27
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,64)
    data.check(all(ch in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ" for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,32)
    data.check(all(ch in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ" for ch in b),"请检查字符串字符。")
    return s.minWindow(a, b)
