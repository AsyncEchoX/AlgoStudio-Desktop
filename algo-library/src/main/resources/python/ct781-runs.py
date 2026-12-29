class Solution:  # @4 封装本题解法。
    def countBinarySubstrings(self, s: str) -> int:  # @5
        n = len(s)  # @6
        total = 0  # @7
        prev = 0  # @8
        cur = 1  # @9
        for i in range(1, n):  # @10
            if s[i] == s[i - 1]:  # @11
                cur += 1  # @12
            else:  # @13
                prev = cur  # @14
                cur = 1  # @15
            if cur <= prev:  # @17
                total += 1  # @18
        return total  # @21
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,64)
    data.check(all(ch in "01" for ch in a),"请检查字符串字符。")
    return s.countBinarySubstrings(a)
