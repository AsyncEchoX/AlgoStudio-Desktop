class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestPalindrome(self, s: str) -> str:  # @5
        start, best = 0, 0  # @6
        for c in range(2 * len(s) - 1):  # @7
            lo, hi = c // 2, (c + 1) // 2  # @8
            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:  # @9
                lo -= 1  # @10
                hi += 1  # @11
            if hi - lo - 1 > best:  # @13
                start = lo + 1  # @14
                best = hi - lo - 1  # @15
        return s[start:start + best]  # @18
# %%
def solve(data, s):
    x = data.line()
    data.check(len(x) <= 18 and len(x.encode('utf-16-le')) // 2 == len(x), '最多 18 个单 UTF-16 单元字符')
    return s.longestPalindrome(x)
