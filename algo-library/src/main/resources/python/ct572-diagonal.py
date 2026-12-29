class Solution:  # @4 封装本题解法。
    def longestRepeatingSubstring(self, s: str) -> int:  # @5
        n = len(s)  # @6
        best = 0  # @7
        for gap in range(1, n):  # @8
            run = 0  # @9
            for i in range(gap, n):  # @10
                if s[i] == s[i - gap]:  # @11
                    run += 1  # @12
                    best = max(best, run)  # @13
                else:  # @14
                    run = 0  # @15
        return best  # @19
# %%
def solve(data, s):
    a = data.line()
    data.check(1 <= len(a) <= 48 and all('a' <= c <= 'z' for c in a), '请核对小写字母与长度。')
    return s.longestRepeatingSubstring(a)
