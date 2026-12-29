class Solution:  # @4 封装本题解法。
    def distinctSubseqII(self, s: str) -> int:  # @5
        mod = 1000000007  # @6
        ends = [0] * 26  # @7
        total = 0  # @8
        for i in range(len(s)):  # @9
            c = ord(s[i]) - ord('a')  # @10
            fresh = (total + 1) % mod  # @11
            total = (total - ends[c] + mod) % mod  # @12
            ends[c] = fresh  # @13
            total = (total + fresh) % mod  # @14
        return total  # @16
# %%
def solve(data, s):
    a = data.line()
    data.check(1 <= len(a) <= 80 and all('a' <= ch <= 'z' for ch in a), "请输入 1 至 80 个小写英文字母。")
    return s.distinctSubseqII(a)
