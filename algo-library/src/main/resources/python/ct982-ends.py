class Solution:  # @4 封装本题解法。
    def minFlipsMonoIncr(self, s: str) -> int:  # @5
        n = len(s)  # @6
        zero = 0  # @7
        one = 0  # @8
        for i in range(0, n):  # @9
            bit = int(s[i])  # @10
            one = min(zero, one) + 1 - bit  # @11
            zero += bit  # @12
        return min(zero, one)  # @14
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all(ch in "01" for ch in a),"请检查字符串字符。")
    return s.minFlipsMonoIncr(a)
