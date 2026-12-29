class Solution:  # @4 封装本题解法。
    def lastSubstring(self, s: str) -> str:  # @5
        n = len(s)  # @6
        i = 0  # @7
        for j in range(1, n):  # @8
            k = 0  # @9
            while j + k < n and s[i + k] == s[j + k]:  # @10
                k += 1  # @11
            better = j + k < n and s[i + k] < s[j + k]  # @13
            if better:  # @14
                i = j  # @15
        return s[i:]  # @18
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,64)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    return s.lastSubstring(a)
