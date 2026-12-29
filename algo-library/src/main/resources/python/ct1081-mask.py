class Solution:  # @4 封装本题解法。
    def splitLoopedString(self, strs: list[str]) -> str:  # @5
        n = len(strs)  # @6
        rev = [""] * (n)  # @7
        for i in range(0, n):  # @8
            rev[i] = strs[i][::-1]  # @9
        best = ""  # @11
        size = 1 << n  # @12
        for mask in range(0, size):  # @13
            ring = ""  # @14
            for i in range(0, n):  # @15
                if (mask & (1 << i)) != 0:  # @16
                    ring += rev[i]  # @17
                else:  # @18
                    ring += strs[i]  # @19
            length = len(ring)  # @22
            twice = ring + ring  # @23
            for i in range(0, length):  # @24
                candidate = twice[i:i + length]  # @25
                if candidate > best:  # @26
                    best = candidate  # @27
        return best  # @31
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,8)
    for w in a:
        data.range(len(w),1,12)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    return s.splitLoopedString(a)
