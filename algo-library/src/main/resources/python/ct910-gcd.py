class Solution:  # @4 封装本题解法。
    def gcdOfStrings(self, str1: str, str2: str) -> str:  # @5
        m = len(str1)  # @6
        n = len(str2)  # @7
        valid = str1 + str2 == str2 + str1  # @8
        if not valid:  # @9
            return ""  # @10
        while n > 0:  # @12
            r = m % n  # @13
            m = n  # @14
            n = r  # @15
        return str1[:m]  # @17
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,64)
    data.check(all(ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,64)
    data.check(all(ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for ch in b),"请检查字符串字符。")
    return s.gcdOfStrings(a, b)
