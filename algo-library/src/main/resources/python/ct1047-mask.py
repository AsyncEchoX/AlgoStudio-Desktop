class Solution:  # @4 封装本题解法。
    def minDeletionSize(self, strs: list[str]) -> int:  # @5
        n = len(strs)  # @6
        m = len(strs[0])  # @7
        size = 1 << m  # @8
        best = m  # @9
        for mask in range(0, size):  # @10
            ok = True  # @11
            for i in range(1, n):  # @12
                order = 0  # @13
                for j in range(0, m):  # @14
                    if order == 0 and (mask & (1 << j)) != 0:  # @15
                        order = ord(strs[i - 1][j]) - ord(strs[i][j])  # @16
                if order > 0:  # @19
                    ok = False  # @20
            if ok:  # @23
                kept = mask.bit_count()  # @24
                best = min(best, m - kept)  # @25
        return best  # @28
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,24)
    for w in a:
        data.range(len(w),1,10)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    data.check(all(len(w)==len(a[0]) for w in a),"请保持单词等长。")
    return s.minDeletionSize(a)
