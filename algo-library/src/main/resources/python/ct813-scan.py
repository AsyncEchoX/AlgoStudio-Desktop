class Solution:  # @4 封装本题解法。
    def minWindow(self, s: str, pattern: str) -> str:  # @5
        n = len(s)  # @6
        m = len(pattern)  # @7
        best = n + 1  # @8
        start = 0  # @9
        i = 0  # @10
        while i < n:  # @11
            j = 0  # @12
            while i < n and j < m:  # @13
                if s[i] == pattern[j]:  # @14
                    j += 1  # @15
                i += 1  # @17
            if j < m:  # @19
                break  # @20
            end = i  # @22
            while j > 0:  # @23
                i -= 1  # @24
                if s[i] == pattern[j - 1]:  # @25
                    j -= 1  # @26
            left = i  # @29
            if end - left < best:  # @30
                start = left  # @31
                best = end - left  # @32
            i = left + 1  # @34
        if best > n:  # @36
            return ""  # @37
        return s[start:start + best]  # @39
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,64)
    data.check(all(ch in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ" for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,32)
    data.check(all(ch in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ" for ch in b),"请检查字符串字符。")
    return s.minWindow(a, b)
