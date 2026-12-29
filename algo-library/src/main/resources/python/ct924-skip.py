class Solution:  # @4 封装本题解法。
    def lastSubstring(self, s: str) -> str:  # @5
        n = len(s)  # @6
        i = 0  # @7
        j = 1  # @8
        k = 0  # @9
        while j + k < n:  # @10
            a = s[i + k]  # @11
            b = s[j + k]  # @12
            if a == b:  # @13
                k += 1  # @14
            else:  # @15
                if a < b:  # @16
                    i = max(i + k + 1, j)  # @17
                    j = i + 1  # @18
                else:  # @19
                    j += k + 1  # @20
                k = 0  # @22
        return s[i:]  # @25
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,64)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    return s.lastSubstring(a)
