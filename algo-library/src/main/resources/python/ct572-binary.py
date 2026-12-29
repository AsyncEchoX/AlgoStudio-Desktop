class Solution:  # @4 封装本题解法。
    def longestRepeatingSubstring(self, s: str) -> int:  # @5
        n = len(s)  # @6
        lo, hi = 0, n - 1  # @7
        while lo < hi:  # @8
            mid = (lo + hi + 1) // 2  # @9
            seen = set()  # @10
            found = False  # @11
            for i in range(n - mid + 1):  # @12
                part = s[i:i+mid]  # @13
                if part in seen:  # @14
                    found = True  # @15
                    break  # @16
                seen.add(part)  # @18
            if found:  # @20
                lo = mid  # @21
            else:  # @22
                hi = mid - 1  # @23
        return lo  # @26
# %%
def solve(data, s):
    a = data.line()
    data.check(1 <= len(a) <= 48 and all('a' <= c <= 'z' for c in a), '请核对小写字母与长度。')
    return s.longestRepeatingSubstring(a)
