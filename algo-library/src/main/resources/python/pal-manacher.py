class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestPalindrome(self, s: str) -> str:  # @5
        n = 2 * len(s) + 1  # @6
        a = [0] * n  # @7
        p = [0] * n  # @8
        for i in range(n):  # @9
            a[i] = -1 if i % 2 == 0 else s[i // 2]  # @10
        center, right, start, best = 0, 0, 0, 0  # @12
        for i in range(n):  # @13
            if i < right:  # @14
                mirror = 2 * center - i  # @15
                p[i] = min(p[mirror], right - i)  # @16
            while i - p[i] > 0 and i + p[i] + 1 < n and a[i - p[i] - 1] == a[i + p[i] + 1]:  # @18
                p[i] += 1  # @19
            if i + p[i] > right:  # @21
                center = i  # @22
                right = i + p[i]  # @23
            if p[i] > best:  # @25
                start = (i - p[i]) // 2  # @26
                best = p[i]  # @27
        return s[start:start + best]  # @30
# %%
def solve(data, s):
    x = data.line()
    data.check(len(x) <= 18 and len(x.encode('utf-16-le')) // 2 == len(x), '最多 18 个单 UTF-16 单元字符')
    return s.longestPalindrome(x)
