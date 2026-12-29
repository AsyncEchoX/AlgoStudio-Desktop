class Solution:  # @4 封装本题解法。
    def gcdOfStrings(self, str1: str, str2: str) -> str:  # @5
        m = len(str1)  # @6
        n = len(str2)  # @7
        limit = min(m, n)  # @8
        for d in range(limit, 0, -1):  # @9
            if m % d == 0 and n % d == 0:  # @10
                i = d  # @11
                while i < m and str1[i] == str1[i % d]:  # @12
                    i += 1  # @13
                j = 0  # @15
                while j < n and str2[j] == str1[j % d]:  # @16
                    j += 1  # @17
                if i == m and j == n:  # @19
                    return str1[:d]  # @20
        return ""  # @24
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,64)
    data.check(all(ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,64)
    data.check(all(ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for ch in b),"请检查字符串字符。")
    return s.gcdOfStrings(a, b)
