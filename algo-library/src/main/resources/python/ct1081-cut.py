class Solution:  # @4 封装本题解法。
    def splitLoopedString(self, strs: list[str]) -> str:  # @5
        n = len(strs)  # @6
        rev = [""] * (n)  # @7
        for i in range(0, n):  # @8
            rev[i] = strs[i][::-1]  # @9
        best = ""  # @11
        for i in range(0, n):  # @12
            buf = []  # @13
            for step in range(1, n):  # @14
                j = (i + step) % n  # @15
                pick = max(strs[j], rev[j])  # @16
                buf.append(pick)  # @17
            middle = "".join(buf)  # @19
            for side in range(0, 2):  # @20
                part = strs[i] if side == 0 else rev[i]  # @21
                for j in range(0, len(part)):  # @22
                    candidate = part[j:] + middle + part[:j]  # @23
                    if candidate > best:  # @24
                        best = candidate  # @25
        return best  # @30
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,8)
    for w in a:
        data.range(len(w),1,12)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    return s.splitLoopedString(a)
