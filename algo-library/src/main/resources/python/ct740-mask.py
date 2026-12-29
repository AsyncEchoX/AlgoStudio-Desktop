class Solution:  # @4 封装本题解法。
    def canConstruct(self, s: str, k: int) -> bool:  # @5
        n = len(s)  # @6
        if k > n:  # @7
            return False  # @8
        mask = 0  # @10
        for i in range(0, n):  # @11
            c = ord(s[i]) - ord('a')  # @12
            mask ^= 1 << c  # @13
        remain = k  # @15
        while remain > 0 and mask != 0:  # @16
            mask &= mask - 1  # @17
            remain -= 1  # @18
        return mask == 0  # @20
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,64)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.range(data.num(),1,80)
    return s.canConstruct(a, b)
